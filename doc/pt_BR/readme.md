# Lattes2Orcid — Manual do Usuário

**Versão 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página do projeto](https://github.com/mpquemel/lattes2orcid)

## 1. Descrição

O **Lattes2Orcid** (`lattes2orcid`) converte o XML de um **Currículo Lattes** (CNPq, Brasil) em três arquivos que ajudam a importar os dados do pesquisador para o **ORCID**:

1. **BibTeX (`.bib`) com as publicações** — para importar no ORCID **Works** (Works → Add → Add BibTeX). Só as produções bibliográficas entram neste arquivo.
2. **XML ORCID 3.0** com formação acadêmica e atuação profissional — para uso com a API do ORCID ou como referência estruturada.
3. **Guia HTML acessível** — com os dados de Education e Employment prontos para preencher manualmente no ORCID, em uma estrutura de cabeçalhos que o NVDA lê com **H**, **K** e as setas.

O objetivo principal é separar **publicações** de **afiliações**, evitando o problema comum de entradas do Lattes aparecerem como "outros trabalhos" no ORCID.

## 2. Requisitos

- **NVDA 2026.1 ou superior** (Python 3.13, 64 bits).
- **Windows 10 ou superior**.
- O **XML do seu Currículo Lattes** (baixado da plataforma Lattes do CNPq).
- Permissão de escrita na pasta onde está o XML (os três arquivos são criados ao lado dele).
- **Nenhuma conexão com a internet é necessária.**

## 3. Instalação

1. Baixe o pacote `lattes2orcid-1.0.0.nvda-addon`.
2. Abra o arquivo diretamente ou vá em **Menu NVDA → Ferramentas → Loja de Complementos → Instalar a partir de fonte externa** e selecione o arquivo baixado.
3. Confirme a instalação e reinicie o NVDA quando for solicitado.
4. Pressione **NVDA+Shift+Alt+L** para começar.

Para remover depois: **Menu NVDA → Ferramentas → Loja de Complementos → Complementos instalados → Lattes2Orcid → Remover**.

## 4. Comandos e atalhos de teclado

| Atalho | Categoria | Ação |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Abre o seletor de arquivo para escolher o XML do Lattes. |

> **Nota.** Nas versões anteriores o atalho era **NVDA+L**, que no layout de teclado *Laptop* do NVDA é o comando nativo de ler a linha atual. O atalho foi mudado para **NVDA+Shift+Alt+L** para evitar esse conflito. Você pode definir outro gesto em **Menu NVDA → Preferências → Definir Gestos → Lattes2Orcid**.

## 5. Uso passo a passo

1. Exporte o XML do seu Currículo Lattes na plataforma Lattes do CNPq e salve no computador (por exemplo `4629884576807167.xml`).
2. Pressione **NVDA+Shift+Alt+L**. O diálogo de seleção de arquivo abre.
3. Escolha o arquivo XML e pressione **Enter**.
4. O complemento anuncia `Convertendo Lattes para ORCID...` e trabalha em segundo plano.
5. Ao terminar, três arquivos são criados **na mesma pasta do XML**:

| Arquivo | Conteúdo |
|---|---|
| `<nome>_publicacoes.bib` | BibTeX com as publicações (importar no ORCID Works) |
| `<nome>_orcid_afiliacoes.xml` | XML ORCID 3.0 com Education e Employment |
| `<nome>_guia_orcid.html` | Guia HTML acessível para preencher manualmente |

6. O NVDA anuncia `Concluído: N publicações, M afiliações.` e mostra um relatório com o número de entradas e o caminho de cada arquivo, perguntando se quer abrir a pasta. Escolha **Sim** para abri-la no Explorador do Windows.

### 5.1 Exemplo com um currículo real

Com o XML `4629884576807167.xml` (7 publicações, 6 formações e 8 vínculos), o complemento cria:

- `4629884576807167_publicacoes.bib` — 7 entradas BibTeX (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 formações e 8 vínculos;
- `4629884576807167_guia_orcid.html` — o guia com os mesmos dados.

> **Dica.** O arquivo `.bib` cita o próprio nome no guia HTML (por exemplo `4629884576807167_publicacoes.bib`), então não há dúvida sobre qual arquivo selecionar no ORCID.

### 5.2 O que é convertido para BibTeX

| Produção Lattes | Tipo BibTeX |
|---|---|
| Artigo em periódico | `@article` |
| Trabalho em evento (anais) | `@inproceedings` |
| Capítulo de livro | `@incollection` |
| Livro | `@book` |
| Texto em jornal/revista | `@article` |
| Tese / dissertação | `@phdthesis` / `@mastersthesis` |

Cada entrada leva título, ano, autores (convertidos para `Sobrenome, Nome`), periódico/booktitle, volume, number (fascículo ou série), páginas, ISSN, DOI, URL e nota (ISBN, data ou natureza, quando houver).

> **Nota.** Só produções bibliográficas são convertidas. Produções técnicas (software, patentes, produtos) não entram nesta versão.

### 5.3 O que vai no XML ORCID e no guia HTML

- **Education:** graduação, especialização, mestrado, doutorado, pós-doutorado, mestrado profissional — com instituição, curso, ano de início e de fim (vazio quando em andamento).
- **Employment:** instituição e cargo (os campos de preenchimento do Lattes `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` são usados nesta ordem; sentinelas do Lattes como `LIVRE` são ignoradas).

> **Nota.** A **interface web** do ORCID não aceita importação de XML para Education e Employment. Use o **guia HTML** para preencher manualmente — o guia lista cada entrada com Organization, Department, Degree/Role, Start e End, prontos para copiar e colar. O XML serve à API do ORCID e como referência estruturada.

## 6. Configuração

Não há painel de configurações: o complemento não tem opções a configurar. O atalho pode ser alterado em **Menu NVDA → Preferências → Definir Gestos → Lattes2Orcid**.

## 7. Privacidade

O complemento funciona offline: lê apenas o XML que você selecionou e grava os três arquivos ao lado dele. Não se conecta à internet e não envia dados a lugar algum.

## 8. Solução de problemas

- **"Selecione o XML do Lattes"** — o diálogo abriu vazio; verifique se o arquivo XML está salvo no disco.
- **"Nenhuma entrada encontrada no XML."** — o arquivo não é um XML do Currículo Lattes ou não tem produções bibliográficas/afiliações; confirme a exportação na plataforma Lattes.
- **"Erro durante a conversão. Verifique o log."** — o XML está corrompido ou a pasta não tem permissão de escrita; veja os detalhes no log do NVDA (**Menu NVDA → Ferramentas → Ver log**).
- **"Não é possível gravar em disco neste modo."** — o NVDA está em modo seguro ou não pode gravar com a configuração atual; faça na sessão normal.
- **O atalho não responde** — confira o gesto em **Definir Gestos** e se o complemento está ativado.
- **No ORCID as entradas aparecem como "outros trabalhos"** — é justamente o motivo do complemento: importe o `.bib` só em **Works** e preencha Education/Employment manualmente com o guia HTML.

## 9. Histórico de versões

### 1.0.0

- Versão inicial.
- Converte o XML do Lattes em BibTeX (publicações), XML ORCID 3.0 (education/employment) e guia HTML acessível.
- Tratamento de ISSN e DOI, filtragem de sentinelas do Lattes, suporte a pós-doutorado e mestrado profissional.
- Interface e manual traduzidos em 17 idiomas.

## 10. Licença

GPL v2 — mesma licença do NVDA.

## 11. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
