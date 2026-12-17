"""같은 CNN으로 Step 1~3을 각각 학습해 검증 정확도를 비교"""
import argparse
import json

import numpy as np
import torch
from torch import nn

from model import SignCNN
from preprocess import STEPS, normalize
from synth import CLASSES, make_set


def tensor(images, step):
    return torch.from_numpy(np.stack([normalize(step(i)) for i in images]))


def run(step, train, val, epochs, seed):
    torch.manual_seed(seed)
    x, y = tensor(train[0], step), torch.from_numpy(train[1])
    vx, vy = tensor(val[0], step), torch.from_numpy(val[1])
    model = SignCNN(len(CLASSES))
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    loss_fn = nn.CrossEntropyLoss()
    history = []
    for _ in range(epochs):
        model.train()
        for idx in torch.randperm(len(x)).split(64):
            opt.zero_grad()
            loss_fn(model(x[idx]), y[idx]).backward()
            opt.step()
        model.eval()
        with torch.no_grad():
            history.append(float((model(vx).argmax(1) == vy).float().mean()))
    return history


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--epochs", type=int, default=10)
    ap.add_argument("--per-class", type=int, default=100)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()

    train = make_set(args.per_class, args.seed)
    val = make_set(max(args.per_class // 4, 10), args.seed + 1000)
    result = {}
    for name, step in STEPS.items():
        result[name] = run(step, train, val, args.epochs, args.seed)
        print(name, " ".join(f"{a:.3f}" for a in result[name]))
    with open("result.json", "w") as f:
        json.dump(result, f, indent=2)
