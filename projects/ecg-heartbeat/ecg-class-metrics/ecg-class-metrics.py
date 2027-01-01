import torch

def per_class_metrics(predicted: torch.Tensor,
                      truth: torch.Tensor,
                      num_classes: int) -> dict:

    C = torch.zeros(
        (num_classes, num_classes),
        dtype=torch.long
    )

    for t, p in zip(truth, predicted):
        C[t, p] += 1

    tp = torch.diag(C)

    actual = torch.sum(C, dim=1)
    predicted_count = torch.sum(C, dim=0)

    sensitivity = torch.where(
        actual > 0,
        tp / actual,
        0.0
    )

    precision = torch.where(
        predicted_count > 0,
        tp / predicted_count,
        0.0
    )

    return {
        "confusion": C.tolist(),
        "sensitivity": sensitivity.tolist(),
        "precision": precision.tolist()
    }