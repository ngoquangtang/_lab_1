"""
Day 1 — LLM API Foundation
AICB-P1: AI Practical Competency Program, Phase 1

Instructions:
    1. Fill in every section marked with TODO.
    2. Do NOT change function signatures.
    3. Copy this file to solution/solution.py when done.
    4. Run: pytest tests/ -v
"""

import os
import time
from typing import Any, Callable
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# ---------------------------------------------------------------------------
# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
    prompt: str,
    model: str = OPENAI_MODEL,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API and return the response text + latency.

    Args:
        prompt:      The user message to send.
        model:       The OpenAI model to use (default: gpt-4o).
        temperature: Sampling temperature (0.0 – 2.0).
        top_p:       Nucleus sampling threshold.
        max_tokens:  Maximum number of tokens to generate.

    Returns:
        A tuple of (response_text: str, latency_seconds: float).

    Hint:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    """
    # TODO: import OpenAI, create client, call chat.completions.create,
    #       measure start/end time, return (response_text, latency)
    # Khởi tạo client. Nếu không truyền api_key, OpenAI mặc định sẽ tìm biến môi trường OPENAI_API_KEY.
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Bắt đầu đo thời gian
    start_time = time.time()
    
    # Gọi API tạo nội dung chat
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens
    )
    
    # Kết thúc đo thời gian và tính độ trễ
    end_time = time.time()
    latency_seconds = end_time - start_time
    
    # Trích xuất nội dung văn bản từ phản hồi
    response_text = response.choices[0].message.content
    
    return response_text, latency_seconds
    
    # raise NotImplementedError("Implement call_openai")


# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API using gpt-4o-mini and return the
    response text + latency.

    Args:
        prompt:      The user message to send.
        temperature: Sampling temperature (0.0 – 2.0).
        top_p:       Nucleus sampling threshold.
        max_tokens:  Maximum number of tokens to generate.

    Returns:
        A tuple of (response_text: str, latency_seconds: float).

    Hint:
        Reuse call_openai() by passing model=OPENAI_MINI_MODEL.
    """
    # # TODO: call call_openai with model=OPENAI_MINI_MODEL
    # raise NotImplementedError("Implement call_openai_mini")
    return call_openai(
        prompt=prompt, 
        model=OPENAI_MINI_MODEL, 
        temperature=temperature, 
        top_p=top_p, 
        max_tokens=max_tokens
    )


# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:
    """
    Call both gpt-4o and gpt-4o-mini with the same prompt and return a
    comparison dictionary.

    Args:
        prompt: The user message to send to both models.

    Returns:
        A dict with keys:
            - "gpt4o_response":      str
            - "mini_response":       str
            - "gpt4o_latency":       float
            - "mini_latency":        float
            - "gpt4o_cost_estimate": float  (estimated USD for the response)

    Hint:
        Cost estimate = (len(response.split()) / 0.75) / 1000 * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
        (0.75 words ≈ 1 token is a rough approximation)
    """
    # # TODO: call call_openai and call_openai_mini, assemble and return the dict
    # raise NotImplementedError("Implement compare_models")
    gpt4o_text, gpt4o_latency = call_openai(prompt)
    mini_text, mini_latency = call_openai_mini(prompt)
    
    # Ước tính chi phí dựa trên số lượng từ (1 token ~ 0.75 words)
    words = len(gpt4o_text.split())
    tokens_estimate = words / 0.75
    gpt4o_cost = (tokens_estimate / 1000) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
    
    return {
        "gpt4o_response": gpt4o_text,
        "mini_response": mini_text,
        "gpt4o_latency": gpt4o_latency,
        "mini_latency": mini_latency,
        "gpt4o_cost_estimate": gpt4o_cost
    }


# ---------------------------------------------------------------------------
# Task 4 — Streaming chatbot with conversation history
# ---------------------------------------------------------------------------
def streaming_chatbot() -> None:
    """
    Run an interactive streaming chatbot in the terminal.

    Behaviour:
        - Streams tokens from OpenAI as they arrive (print each chunk).
        - Maintains the last 3 conversation turns in history.
        - Typing 'quit' or 'exit' ends the loop.

    Hints:
        - Keep a list `history` of {"role": ..., "content": ...} dicts.
        - Use stream=True in client.chat.completions.create() and iterate:
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                print(delta, end="", flush=True)
        - After each turn, append the assistant reply to history.
        - Trim history to the last 3 turns: history = history[-3:]
    """
    # # TODO: enter while-loop, read user input, stream response, maintain history
    # raise NotImplementedError("Implement streaming_chatbot")
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    history = []

    print("=== Starting chatbot (type 'quit' or 'exit' to exit) ===")
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['quit', 'exit']:
            print("Chat ended.")
            break
            
        history.append({"role": "user", "content": user_input})
        
        print("Bot: ", end="", flush=True)
        
        try:
            stream = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=history,
                stream=True
            )
            
            full_response = ""
            for chunk in stream:
                # Lấy delta từ stream, dùng chuỗi rỗng nếu None
                delta = chunk.choices[0].delta.content or ""
                print(delta, end="", flush=True)
                full_response += delta
                
            print() # Xuống dòng khi model hoàn tất trả lời
            history.append({"role": "assistant", "content": full_response})
            
            # Giữ lại 3 lượt hội thoại gần nhất (mỗi lượt gồm 1 user + 1 assistant = 6 messages)
            history = history[-6:]
            
        except Exception as e:
            print(f"\n[Error] {e}")


# ---------------------------------------------------------------------------
# Bonus Task A — Retry with exponential backoff
# ---------------------------------------------------------------------------
def retry_with_backoff(
    fn: Callable,
    max_retries: int = 3,
    base_delay: float = 0.1,
) -> Any:
    """
    Call fn(). If it raises an exception, retry up to max_retries times
    with exponential backoff (base_delay * 2^attempt).

    Args:
        fn:          Zero-argument callable to execute.
        max_retries: Maximum number of retry attempts.
        base_delay:  Initial delay in seconds before the first retry.

    Returns:
        The return value of fn() on success.

    Raises:
        The last exception raised by fn() after all retries are exhausted.
    """
    # TODO: implement retry loop with exponential backoff
    # raise NotImplementedError("Implement retry_with_backoff")
    attempt = 0
    while True:
        try:
            return fn()
        except Exception as e:
            attempt += 1
            if attempt > max_retries:
                raise e # Trả về lỗi nếu đã vượt quá số lần retry
            
            # Tính thời gian chờ (delay) theo cơ chế exponential backoff
            sleep_time = base_delay * (2 ** (attempt - 1))
            time.sleep(sleep_time)


# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    """
    Run compare_models on each prompt in the list.

    Args:
        prompts: List of prompt strings.

    Returns:
        List of dicts, each being the compare_models result with an extra
        key "prompt" containing the original prompt string.
    """
    # TODO: iterate over prompts, call compare_models, add "prompt" key
    # raise NotImplementedError("Implement batch_compare")
    # results = []
    # for prompt in prompts:
    #     comparison_result = compare_models(prompt)
    #     comparison_result["prompt"] = prompt
    #     results.append(comparison_result)
        
    # return results
    results = []
    for prompt in prompts:
        comparison_result = compare_models(prompt)
        comparison_result["prompt"] = prompt
        results.append(comparison_result)
        
    return results


# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:
    """
    Format a list of compare_models results as a readable text table.

    Args:
        results: List of dicts as returned by batch_compare.

    Returns:
        A formatted string table with columns:
        Prompt | GPT-4o Response | Mini Response | GPT-4o Latency | Mini Latency

    Hint:
        Truncate long text to 40 characters for readability.
    """
    # TODO: build and return a formatted table string
    # raise NotImplementedError("Implement format_comparison_table")
    row_format = "{:<42} | {:<42} | {:<42} | {:<14} | {:<12}"
    header = row_format.format(
        "Prompt", "GPT-4o Response", "Mini Response", "GPT-4o Latency", "Mini Latency"
    )
    separator = "-" * len(header)
    
    lines = [header, separator]
    
    for row in results:
        # Cắt ngắn chuỗi nếu quá dài (hơn 40 ký tự)
        prompt_trunc = row['prompt'][:39] + "…" if len(row['prompt']) > 40 else row['prompt']
        gpt4o_trunc = row['gpt4o_response'][:39] + "…" if len(row['gpt4o_response']) > 40 else row['gpt4o_response']
        mini_trunc = row['mini_response'][:39] + "…" if len(row['mini_response']) > 40 else row['mini_response']
        
        # Định dạng dòng hiện tại
        line = row_format.format(
            prompt_trunc, 
            gpt4o_trunc, 
            mini_trunc, 
            f"{row['gpt4o_latency']:.2f}s", 
            f"{row['mini_latency']:.2f}s"
        )
        lines.append(line)
        
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Entry point for manual testing
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # test_prompt = "Explain the difference between temperature and top_p in one sentence."
    # # print("=== Comparing models ===")
    # # result = compare_models(test_prompt)
    # # for key, value in result.items():
    # #     print(f"{key}: {value}")

    # # print("\n=== Starting chatbot (type 'quit' to exit) ===")
    # # streaming_chatbot()
    
    # response_text, latency_seconds = call_openai(test_prompt)
    # print(f"Response: {response_text}")
    # print(f"Latency: {latency_seconds:.2f} seconds")
    
    
    test_prompt = "Explain the difference between temperature and top_p in one sentence."
    
    print("=== Testing Single Call ===")
    response_text, latency_seconds = call_openai(test_prompt)
    print(f"Response: {response_text}")
    print(f"Latency: {latency_seconds:.2f} seconds\n")

    print("=== Comparing models ===")
    result = compare_models(test_prompt)
    for key, value in result.items():
        # Xử lý format độ trễ để in ra nhìn gọn hơn
        if isinstance(value, float):
            print(f"{key}: {value:.4f}")
        else:
            print(f"{key}: {value}")

    print("\n=== Testing Batch Compare ===")
    prompts_to_test = [
        "What is 2+2?",
        "Write a haiku about Python.",
        "Explain the theory of relativity in simple terms."
    ]
    batch_results = batch_compare(prompts_to_test)
    print(format_comparison_table(batch_results))

    print("\n")
    
