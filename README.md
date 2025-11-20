# KV Cache Performance Demonstration

This project demonstrates the performance benefits of using Key-Value (KV) caching in transformer-based language models, specifically using GPT-2.

## Overview

KV caching is an optimization technique used in transformer models during text generation. It stores the key and value tensors from previous tokens, avoiding redundant computations and significantly speeding up the generation process.

This notebook compares text generation performance with and without KV caching, showing the dramatic speed improvements that caching provides.

## What is KV Caching?

In transformer models, during autoregressive text generation:
- **Without KV cache**: The model recomputes attention for all previous tokens at each generation step
- **With KV cache**: The model stores and reuses key-value pairs from previous tokens, only computing attention for the new token

This results in significant speedup, especially for longer sequences.

## Features

- Loads GPT-2 model and tokenizer from Hugging Face
- Implements streaming text generation using `TextIteratorStreamer`
- Compares generation speed with `use_cache=True` vs `use_cache=False`
- Displays real-time token generation
- Measures and reports execution time for both scenarios

## Requirements

- Python 3.7+
- PyTorch
- Transformers library
- CUDA-capable GPU (optional, but recommended for better performance)

See `requirements.txt` for specific package versions.

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Running in Jupyter Notebook

1. Open the notebook:
```bash
jupyter notebook kv_cache.ipynb
```

2. Run all cells to see the performance comparison

### Running in Google Colab

1. Upload `kv_cache.ipynb` to Google Colab
2. (Optional) Enable GPU: Runtime → Change runtime type → Hardware accelerator → GPU
3. Run all cells

## Example Output

```
=== With KV caching ===
The next day is bright and sunny, and the sun is shining...

Use cache = True, Time taken: 5.493 seconds

=== Without KV caching ===
The next day is bright and sunny, and the sun is shining...

Use cache = False, Time taken: 22.503 seconds
```

## How It Works

The code:
1. Loads the GPT-2 model and tokenizer
2. Defines a `stream_output()` function that:
   - Creates a `TextIteratorStreamer` for real-time output
   - Runs model generation in a separate thread
   - Streams tokens as they're generated
   - Measures execution time
3. Runs the generation twice: once with caching, once without

## Technical Details

- **Model**: GPT-2 (124M parameters)
- **Max new tokens**: 100
- **Streaming**: Uses threading to enable real-time token display
- **Timing**: Measures wall-clock time from first to last token

## Notes

- The first run may be slower due to model loading and initialization
- Performance improvements are more dramatic with longer sequences
- GPU acceleration will significantly improve overall speed but the relative speedup from KV caching remains consistent

## License

This is a demonstration project for educational purposes.

## References

- [Hugging Face Transformers Documentation](https://huggingface.co/docs/transformers/)
- [GPT-2 Model](https://huggingface.co/gpt2)
- [Understanding KV Cache in Transformers](https://huggingface.co/docs/transformers/main/en/kv_cache)
