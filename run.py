import torch
import torch.nn as nn

vocab_size = 100
embedding_dim = 5

embedding_layer = nn.Embedding(
    vocab_size,
    embedding_dim
)

token_id = torch.tensor([20])

vector = embedding_layer(token_id)

print(vector)
print("Shape:", vector.shape)