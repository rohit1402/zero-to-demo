import Anthropic from '@anthropic-ai/sdk';
import { env } from '../config.js';
import { LLMError, type ChatMessage, type LLM } from './types.js';

const DEFAULT_MODEL = 'claude-opus-5-5';

/** Claude through the official SDK, with server-side refusal fallback unless ANTHROPIC_FALLBACKS is empty. */
export class AnthropicLLM implements LLM {
  name = 'anthropic';
  client: Anthropic;
  model = env('LLM_MODEL') || DEFAULT_MODEL;
  fallbacks = env('ANTHROPIC_FALLBACKS', 'default');

  constructor(client?: Anthropic) {
    this.client = client ?? new Anthropic();
  }

  private params(messages: ChatMessage[], system: string | undefined, maxTokens: number) {
    return {
      model: this.model,
      max_tokens: maxTokens,
      messages,
      ...(system ? { system } : {}),
      ...(this.fallbacks
        ? { betas: ['server-side-fallback-2026-07-01'], fallbacks: this.fallbacks as 'default' }
        : {}),
    };
  }

  async chat(messages: ChatMessage[], system?: string): Promise<string> {
    try {
      const resp = await this.client.beta.messages.create(this.params(messages, system, 16000));
      if (resp.stop_reason === 'refusal') return 'The model declined this request.';
      return resp.content.map((b) => (b.type === 'text' ? b.text : '')).join('');
    } catch (err) {
      if (err instanceof Anthropic.APIError) throw new LLMError(`Anthropic call failed: ${err.message}`);
      throw err;
    }
  }

  async *stream(messages: ChatMessage[], system?: string): AsyncIterable<string> {
    const stream = this.client.beta.messages.stream(this.params(messages, system, 64000));
    for await (const event of stream) {
      if (event.type === 'content_block_delta' && event.delta.type === 'text_delta') yield event.delta.text;
    }
  }
}
