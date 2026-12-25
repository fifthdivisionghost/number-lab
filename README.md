<div align="center">

# 🔢 Number Lab

**A menu-driven tool that inspects numbers: digit sum, reverse, palindrome, Armstrong, prime, bits, GCD and LCM.**

<a href="https://github.com/fifthdivisionghost/number-lab/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/number-lab/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-a78bfa?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-a78bfa?style=flat-square">

<img src="assets/demo.svg" alt="Number Lab running in a terminal">

</div>

## ✨ Features

- One report per number: digits, palindrome, Armstrong, prime, bits
- GCD and LCM using Euclid's algorithm
- Keeps asking until the input is a valid whole number

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/number-lab.git
cd number-lab
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`while loops` · `% and //` · `Euclid's algorithm` · `Bitwise operators` · `Input validation`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`numbers_lab.py`](numbers_lab.py) | The logic, with no input or printing |
| [`test_numbers_lab.py`](test_numbers_lab.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
