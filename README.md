# Herramienta de reabastecimiento de inventario (Python)

Fase 5 – Evaluación Final POA · UNAD

Programa que recorre una matriz de inventario con el formato
`[Código, Nombre, Stock actual, Stock mínimo requerido]` y calcula la cantidad
exacta a pedir de cada artículo:

- Si el stock actual es menor que el mínimo → se pide `stock mínimo − stock actual`.
- Si el stock actual es mayor o igual al mínimo → se pide `0`.

## Cómo ejecutarlo

```bash
python inventario_reabastecimiento.py
```

Autor: Teylor Rivas Benítez
