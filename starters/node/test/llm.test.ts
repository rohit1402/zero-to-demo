import Anthropic from '@anthropic-ai/sdk';
import OpenAI from 'openai';
import { describe, expect, it } from 'vitest';
import { AnthropicLLM } from '../src/llm/anthropic.js';
import { OpenAICompatibleLLM } from '../src/llm/openai.js';

/** Adapter request shapes, checked offline with a fake fetch. No keys or usage. */
function fakeFetch(seen: { url: string; init: RequestInit }[], reply: object) {
  return async (url: string | URL | Request, init?: RequestInit) => {
    seen.push({ url: String(url), init: init ?? {} });
    return new Response(JSON.stringify(reply), { status: 200, headers: { 'content-type': 'application/json' } });
  };
}

describe('LLM adapters', () => {
  it('anthropic sends system, messages and the fallback beta', async () => {
    const seen: { url: string; init: RequestInit }[] = [];
    const reply = {
      id: 'm', type: 'message', role: 'assistant', model: 'claude-opus-5-5',
      content: [{ type: 'text', text: 'hello' }], stop_reason: 'end_turn', stop_sequence: null,
      usage: { input_tokens: 1, output_tokens: 1 },
    };
    const llm = new AnthropicLLM(new Anthropic({ apiKey: 'test', fetch: fakeFetch(seen, reply) as typeof fetch }));
    expect(await llm.chat([{ role: 'user', content: 'hi' }], 'be brief')).toBe('hello');
    const body = JSON.parse(String(seen[0].init.body));
    expect(body).toMatchObject({ system: 'be brief', fallbacks: 'default', messages: [{ role: 'user', content: 'hi' }] });
    expect(new Headers(seen[0].init.headers).get('anthropic-beta')).toContain('server-side-fallback');
  });

  it('openai-compatible sends the system message first', async () => {
    process.env.LLM_MODEL = 'some-model';
    const seen: { url: string; init: RequestInit }[] = [];
    const reply = { id: 'c', object: 'chat.completion', created: 0, model: 'm', choices: [{ index: 0, finish_reason: 'stop', message: { role: 'assistant', content: 'yo' } }] };
    const llm = new OpenAICompatibleLLM('ollama', new OpenAI({ apiKey: 'k', baseURL: 'http://x/v1', fetch: fakeFetch(seen, reply) as typeof fetch }));
    expect(await llm.chat([{ role: 'user', content: 'hi' }], 'be brief')).toBe('yo');
    expect(JSON.parse(String(seen[0].init.body)).messages[0]).toEqual({ role: 'system', content: 'be brief' });
  });
});
