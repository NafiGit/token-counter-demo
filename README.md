# Token counter demo

Learns BPE-like merges from a small sample and counts tokens. This is a toy: its counts will not match tiktoken or any production tokenizer.

BlogLLM article: <ARTICLE_LINK>

## Run

Python 3, standard library only. From this folder:

```sh
python3 demo.py
python3 test_demo.py
```

## Actual output

```text
<PASTE OUTPUT OF python3 demo.py>
```

## Sources

- Sennrich et al., subword units with BPE: https://arxiv.org/abs/1508.07909
- tiktoken: https://github.com/openai/tiktoken


## Run output

```text
merges: l+o lo+w e+r er+_ low+_ e+w ew+er_ n+ewer_ d+er_ e+s
'low lower': chars=9 tokens=3 ['low_', 'low', 'er_']
'newest widest': chars=13 tokens=11 ['n', 'ew', 'es', 't', '_', 'w', 'i', 'd', 'es', 't', '_']
'zebra': chars=5 tokens=6 ['z', 'e', 'b', 'r', 'a', '_']
```

![Demo output](screenshot.png)

Article: https://blogllm.com/p/what-is-a-token
