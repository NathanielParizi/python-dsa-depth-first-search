# Depth-first search in Python

Visit the reachable vertices of an adjacency-list graph in depth-first order.

## Worked test case

```python
import unittest
from solution import depth_first

class Example(unittest.TestCase):
    def test_example(self):
        self.assertEqual(depth_first([[1, 2], [3], [3], [0]], 0), [0, 1, 3, 2])
```

## Big O complexity

O(V + E) time and O(V + E) auxiliary space for reachable vertices and edges, since a vertex can be queued more than once.

## Run the tests

```sh
python3 -m unittest -v
```
