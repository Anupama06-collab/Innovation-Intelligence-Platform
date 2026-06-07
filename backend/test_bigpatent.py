from datasets import load_dataset

dataset = load_dataset(
    "big_patent",
    "a",
    split="train[:100]"
)

print(dataset[0])