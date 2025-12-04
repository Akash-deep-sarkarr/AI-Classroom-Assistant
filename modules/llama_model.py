import os
import warnings

# Initialize Mistral 7B GGUF model locally - OPTIMIZED FOR SPEED
llm = None
MODEL_PATH = os.path.join("models", "mistral-7b-instruct-v0.1.Q4_K_M.gguf")

try:
    from llama_cpp import Llama

    try:
        llm = Llama(
            model_path=MODEL_PATH,
            n_ctx=4096,              # REDUCED from 8192 for faster processing
            n_threads=12,            # INCREASED from 8 for better parallelization
            n_gpu_layers=20,
            verbose=False,
            n_batch=128,             # ADDED batch size for faster inference
        )
    except Exception as e:
        llm = None
        warnings.warn(f"Failed to load Llama model from '{MODEL_PATH}': {e}")
except Exception:
    llm = None
    warnings.warn("`llama_cpp` not available — running without local LLM.")


def generate_llm_response(prompt: str, max_tokens: int = 256, temperature: float = 0.5) -> str:
    """Generate a response using the local Mistral 7B LLM - OPTIMIZED FOR SPEED.

    If the LLM is not available, returns a helpful placeholder message
    so the UI remains usable for testing.

    Args:
        prompt: The input prompt for the model
        max_tokens: Maximum tokens to generate (REDUCED from 512 for speed)
        temperature: Sampling temperature (0.0-1.0) - REDUCED for consistency

    Returns:
        Generated text response
    """
    if llm is None:
        return (
            "[Local LLM unavailable] Install `llama-cpp-python` and place the GGUF model"
            " file at `models/mistral-7b-instruct-v0.1.Q4_K_M.gguf` to enable full functionality."
        )

    try:
        output = llm(
            prompt=prompt,
            max_tokens=max_tokens,
            temperature=temperature,
            top_p=0.9,               # ADDED for faster sampling
            top_k=40,                # ADDED for faster sampling
        )
        # Handle different output formats from llama-cpp-python
        try:
            return output["choices"][0]["text"].strip()
        except Exception:
            return str(output).strip()
    except Exception as e:
        warnings.warn(f"Error generating LLM response: {e}")
        return "[Error generating response. Please check the model and try again.]"

