# What does a pointer look like, anyway?

> **Como um ponteiro "se parece" (leak via imagem no Flash)**

| Campo | Valor |
|---|---|
| Nº | 004 |
| Data | 2014-08-21 |
| Autor | Chris Evans |
| Tamanho | ~731 palavras (~3 min de leitura) |
| Tags | `Flash`, `info leak`, `ASLR` |
| Link | https://projectzero.google/2014/08/what-does-pointer-look-like-anyway.html |

## Resumo

Mostra bugs de pixels não inicializados em decodificadores de imagem do Flash que vazam memória, e como visualizar a memória vazada como imagem para reconhecer ponteiros e defeitar ASLR.

## Tópicos para estudar

- [ ] Uninitialized memory em decodificação de imagem
- [ ] Memory disclosure para bypass de ASLR
- [ ] Reconhecimento visual de padrões de ponteiros
- [ ] APIs ActionScript para ler pixels de canvas

---
[⬅ Voltar ao índice](../../README.md)
