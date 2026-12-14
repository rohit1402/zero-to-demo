import type { ChatMessage, LLM } from './types.js';

/** Deterministic mock: no keys, no usage. Default during build. */
export class MockLLM implements LLM {
  name = 'mock';

  async chat(messages: ChatMessage[]): Promise<string> {
    const last = [...messages].reverse().find((m) => m.role === 'user');
    return `[mock] You said: ${last?.content ?? ''}`;
  }

  async *stream(messages: ChatMessage[]): AsyncIterable<string> {
    for (const word of (await this.chat(messages)).split(' ')) yield `${word} `;
  }
}
