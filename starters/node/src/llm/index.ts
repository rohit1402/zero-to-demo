import { env } from '../config.js';
import { AnthropicLLM } from './anthropic.js';
import { MockLLM } from './mock.js';
import { OpenAICompatibleLLM, PRESETS } from './openai.js';
import { LLMError, type LLM } from './types.js';

export * from './types.js';

export const providerName = () => env('LLM_PROVIDER', 'mock') || 'mock';

let cached: LLM | undefined;

export function getLLM(): LLM {
  if (cached) return cached;
  const provider = providerName();
  if (provider === 'mock') cached = new MockLLM();
  else if (provider === 'anthropic') cached = new AnthropicLLM();
  else if (provider in PRESETS) cached = new OpenAICompatibleLLM(provider);
  else throw new LLMError(`Unknown LLM_PROVIDER '${provider}'. Use mock, anthropic, openai, gemini, ollama or openai_compatible.`);
  return cached;
}
