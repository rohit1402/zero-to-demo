import OpenAI from 'openai';
import { env } from '../config.js';
import { LLMError, type ChatMessage, type LLM } from './types.js';

/** Any OpenAI-compatible chat API: OpenAI, Gemini, Ollama, OpenRouter, Groq, LM Studio. */
export const PRESETS: Record<string, { baseURL?: string; key?: string }> = {
  openai: { key: 'OPENAI_API_KEY' },
  gemini: { baseURL: 'https://generativelanguage.googleapis.com/v1beta/openai/', key: 'GEMINI_API_KEY' },
  ollama: { baseURL: 'http://localhost:11434/v1' },
  openai_compatible: { key: 'OPENAI_API_KEY' },
};

export class OpenAICompatibleLLM implements LLM {
  name: string;
  model: string;
  client: OpenAI;

  constructor(preset: string, client?: OpenAI) {
    const cfg = PRESETS[preset];
    this.name = preset;
    this.model = env('LLM_MODEL');
    if (!this.model) throw new LLMError(`Set LLM_MODEL for provider '${preset}'.`);
    this.client =
      client ??
      new OpenAI({
        baseURL: env('OPENAI_BASE_URL') || cfg.baseURL,
        apiKey: cfg.key ? env(cfg.key) : 'ollama',
      });
  }

  private messages(messages: ChatMessage[], system?: string) {
    return [...(system ? [{ role: 'system' as const, content: system }] : []), ...messages];
  }

  async chat(messages: ChatMessage[], system?: string): Promise<string> {
    try {
      const resp = await this.client.chat.completions.create({ model: this.model, messages: this.messages(messages, system) });
      return resp.choices[0]?.message.content ?? '';
    } catch (err) {
      if (err instanceof OpenAI.APIError) throw new LLMError(`${this.name} call failed: ${err.message}`);
      throw err;
    }
  }

  async *stream(messages: ChatMessage[], system?: string): AsyncIterable<string> {
    const stream = await this.client.chat.completions.create({
      model: this.model,
      messages: this.messages(messages, system),
      stream: true,
    });
    for await (const chunk of stream) {
      const delta = chunk.choices[0]?.delta?.content;
      if (delta) yield delta;
    }
  }
}
