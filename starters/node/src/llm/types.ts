export type ChatMessage = { role: 'user' | 'assistant'; content: string };

export interface LLM {
  name: string;
  chat(messages: ChatMessage[], system?: string): Promise<string>;
  stream(messages: ChatMessage[], system?: string): AsyncIterable<string>;
}

export class LLMError extends Error {}
