### WhatsApp Sender (PyAutoGUI)

Script simples para enviar mensagens via WhatsApp Web usando PyAutoGUI. Inclui validação básica de números, leitura por arquivo ou CLI, deduplicação opcional, modo dry-run, atraso com jitter e registro em CSV.

### Requisitos

- Python 3.8+
- Windows/macOS/Linux com navegador padrão configurado
- PyAutoGUI

### Instalação

Com `uv` (recomendado):
```bash
uv sync
uv run python main.py --help
```

Com `pip`:
```bash
pip install -r requirements.txt  # se houver
# ou, baseado no pyproject:
pip install pyautogui
```

Observação: a validação HTTP com `requests` não é necessária na versão atual do script. Se desejar usá-la futuramente, adicione `requests` e implemente a checagem.

### Uso

Ajuda das flags:
```bash
python main.py --help
```

Principais opções:
- `--phones, -p`: números separados por vírgula (somente dígitos)
- `--phones-file, -f`: arquivo com números (um por linha ou separados por vírgula)
- `--message, -m`: mensagem a enviar (padrão em `DEFAULT_MESSAGE`)
- `--delay`: atraso base entre envios (segundos)
- `--jitter`: variação aleatória adicional 0..jitter (segundos)
- `--dry-run`: apenas valida/loga, não envia
- `--unique`: remove duplicados preservando a ordem
- `--csv`: caminho do CSV de resultados (padrão: `resultados.csv`)

Exemplos:
```bash
# Enviar números do arquivo e remover duplicados
python main.py -f phones.txt --unique -m "Olá!" --delay 1.5 --jitter 0.7

# Rodar sem enviar (apenas valida e registra)
python main.py -p 5524993012028,5529837428973234 --dry-run

# Usar lista padrão do código e escrever CSV customizado
python main.py --csv envios.csv
```

### Formato do arquivo de números (`phones.txt`)

- Um número por linha, apenas dígitos (E.164 simplificado: 10 a 15 dígitos)
- Linhas em branco e linhas iniciadas com `#` são ignoradas
- Também aceita vírgulas numa mesma linha

Exemplo:
```text
# Comentários são ignorados
5524993012028
5529837428973234
5524993012028, 5521999999999
```

### Validação

- Regex E.164 simples: somente dígitos, comprimento entre 10 e 15
- Números inválidos são acumulados e mostrados em um único alerta no final
- Em `--dry-run`, nada é enviado: apenas valida e registra no CSV

### Envio e automação (PyAutoGUI)

- `pyautogui.FAILSAFE = True` (mover o mouse para o canto superior esquerdo aborta)
- `pyautogui.PAUSE = 0.3` para ergonomia
- O script usa coordenadas fixas para clicar; ajuste conforme sua tela
- Dica: você pode capturar coordenadas com um utilitário próprio (ex.: `pyautogui.mouseInfo()`)
- Alternativa (mais robusta): usar `pyautogui.locateOnScreen()` com imagens de referência

### Atraso com jitter

- Entre envios é aplicado `delay + random(0..jitter)` para simular variação humana e reduzir bloqueios

### CSV de resultados

Por padrão, escreve em `resultados.csv` com colunas:
- `timestamp`: ISO 8601
- `telefone`: número usado
- `status`: `sent`, `error`, `skipped_invalid`, `dry_run`
- `erro`: mensagem de erro quando aplicável

### Resumo e alertas

- Ao final: imprime resumo no console (enviados, pulados, inválidos)
- Mostra um único `alert` com todos os números inválidos

### Boas práticas e limitações

- Certifique-se de estar autenticado no WhatsApp Web
- Evite taxas altas de envio; use `--delay` e `--jitter`
- Coordenadas são sensíveis à resolução e zoom do navegador
- O WhatsApp pode mudar a UI, exigindo ajustes

### Segurança e responsabilidade

- Use apenas com contatos que autorizaram contato
- Respeite termos de uso do WhatsApp e leis anti-spam

### Troubleshooting

- `AttributeError: 'int' object has no attribute 'isdigit'`: mantenha telefones como `str` ou converta antes de validar
- Cliques não funcionam: ajuste coordenadas, desative/ajuste zoom, use `locateOnScreen`
- CSV não grava: verifique permissões e caminho passado em `--csv`

### .gitignore

O repositório inclui um `.gitignore` com exclusões de caches do Python, ambientes virtuais, pastas de IDE, arquivos de SO, `.env` e logs, evitando subir arquivos locais/sensíveis.

### Roadmap (opcionais)

- Detecção por imagem em vez de coordenadas fixas
- Interface para colar mensagem e pré-visualizar
- Validação HTTP do número antes do envio

