# Multi Head Attention: 3 Heads look at 3 things
# Head 1: Link, Head 2: Language, Head 3: Sender
import numpy as np
# Simple attention weights
head1 = 0.8 # Link is suspicious
head2 = 0.6 # Language is suspicious
head3 = 0.9 # Sender is fake
final = (head1 + head2 + head3) / 3
print(f"Phishing Score: {final*100:.1f}%")
