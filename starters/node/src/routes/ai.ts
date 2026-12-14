import { Router } from 'express';
import { getLLM, type ChatMessage } from '../llm/index.js';

export const ai = Router();

ai.post('/ai/chat', async (req, res, next) => {
  try {
    const { messages, system } = req.body as { messages: ChatMessage[]; system?: string };
    const llm = getLLM();
    res.json({ reply: await llm.chat(messages, system), provider: llm.name });
  } catch (err) {
    next(err);
  }
});

/** Server-sent events: data: {"delta": "..."} then data: [DONE]. Same as the FastAPI AI overlay. */
ai.post('/ai/stream', async (req, res, next) => {
  try {
    const { messages, system } = req.body as { messages: ChatMessage[]; system?: string };
    res.setHeader('Content-Type', 'text/event-stream');
    for await (const delta of getLLM().stream(messages, system)) res.write(`data: ${JSON.stringify({ delta })}\n\n`);
    res.end('data: [DONE]\n\n');
  } catch (err) {
    next(err);
  }
});
