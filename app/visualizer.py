try:
    import matplotlib.pyplot as plt
except Exception:
    plt = None


class _StubPlt:
    def __init__(self):
        pass
    def figure(self, *args, **kwargs):
        return self
    def hist(self, data, bins=10):
        return None
    def title(self, t):
        return None
    def tight_layout(self):
        return None
    def savefig(self, path):
        # create a simple placeholder file
        with open(path, 'wb') as f:
            f.write(b'')


def plot_histogram(data, title="Histogram"):
    """Plot histogram using matplotlib if available; otherwise return a minimal stub with savefig."""
    if plt is None:
        return _StubPlt()
    plt.figure(figsize=(6, 4))
    plt.hist(data, bins=10)
    plt.title(title)
    plt.tight_layout()
    return plt
