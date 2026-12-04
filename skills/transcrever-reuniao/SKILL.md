---
name: transcrever-reuniao
description: Use quando o advogado entregar a gravação de uma reunião com cliente (áudio ou vídeo) e pedir a transcrição, o resumo ou "o que ficou decidido". Transcreve no próprio computador com FFmpeg e Whisper e devolve texto e resumo.
---

# Transcrever reunião com cliente

A gravação tem dados de cliente. Tudo roda no computador do advogado. Nunca envie o áudio para serviço externo sem avisar antes e receber o ok.

## Passos

1. **Conferir as ferramentas.** Rode `ffmpeg -version` e `whisper --help`. Se faltar alguma, mostre o comando de instalação do README desta coleção e espere o ok para instalar.
2. **Extrair o áudio:** `ffmpeg -i "<gravacao>" -ar 16000 -ac 1 "<pasta>/audio.wav"`
3. **Transcrever em português:** `whisper "<pasta>/audio.wav" --language pt --model small --output_format txt --output_dir "<pasta>"`. Para áudio ruim, repita com `--model medium` (mais lento).
4. **Entregar dois arquivos na pasta da gravação:**
   - `transcricao.txt`: a conversa em texto, sem cortar nada.
   - `resumo.md` com as seções: Fatos narrados pelo cliente; Datas; Valores; Documentos citados; O que ficou decidido; Pendências (de quem e para quando).
5. **Marcar a dúvida.** Trecho inaudível vira `[inaudível 12:40]`. Nome, valor ou data que você não ouviu com clareza entra no resumo com "(conferir no áudio)".

## Regras
- Não invente fala. O resumo só traz o que está na transcrição.
- Se você não tiver acesso ao computador neste ambiente (Claude no navegador ou no celular), diga isso e explique que esta skill precisa do Claude Code ou do aplicativo no computador.
- O resumo é rascunho: o advogado confere antes de usar.
