# Firmware Patcher

python >= 3.9

usage: patcher.py [-h] [-m ORIGINAL MODIFIED OUTPUT] [-a ORIGINAL PATCH OUTPUT]

A simple firmware patcher.

options:

  -h, --help show this help message and exit

  -m, --make_patch ORIGINAL MODIFIED OUTPUT

  -a, --apply_patch ORIGINAL PATCH OUTPUT

## Examples
Создание дампа
```sh
python patcher.py -m original.bin modified.bin hexdump.patch
```
Применение дампа
```sh
python patcher.py -a new_original.bin hexdump.patch output.bin
```