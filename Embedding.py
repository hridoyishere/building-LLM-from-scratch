
import torch
import torch.nn as nn

# Vocabulary size
vocab_size = 100

# Embedding dimensions
embedding_dim = 4

# Create embedding layer
embedding = nn.Embedding(
    vocab_size,
    embedding_dim
)

# Token IDs
token_ids = torch.tensor([12, 45, 89])

# Convert IDs into vectors
vectors = embedding(token_ids)

print(vectors)
print(vectors.shape)
