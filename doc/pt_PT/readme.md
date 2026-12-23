# Lattes2Orcid — Manual do Utilizador

**Versão 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página do projeto](https://github.com/mpquemel/lattes2orcid)

## 1. Descrição

O **Lattes2Orcid** (`lattes2orcid`) converte o XML de um **Currículo Lattes** (CNPq, Brasil) em três ficheiros que facilitam a importação dos dados do investigador para o **ORCID**:

1. **BibTeX (`.bib`) com as publicações** — para importar em ORCID **Works** (Works → Add → Add BibTeX). Apenas as produções bibliográficas entram neste ficheiro.
2. **XML ORCID 3.0** com formação académica e atividade profissional — para utilização com a ORCID API ou como referência estruturada.
3. **Guia HTML acessível** — com os dados de Education e Employment prontos para preenchimento manual no ORCID, numa estrutura de títulos que o NVDA lê com **H**, **K** e as teclas de seta.

O objetivo principal é separar **publicações** de **afiliações**, evitando o problema comum de as entradas do Lattes aparecerem como "outros trabalhos" no ORCID.

## 2. Requisitos

- **NVDA 2026.1 ou posterior** (Python 3.13, 64-bit).
- **Windows 10 ou posterior**.
- A **exportação XML do seu Currículo Lattes** (transferida da plataforma Lattes do CNPq).
- Permissão de escrita na pasta onde se encontra o XML (os três ficheiros são criados junto a ele).
- **Não é necessária ligação à internet.**

## 3. Instalação

1. Transfira o pacote `lattes2orcid-1.0.0.nvda-addon`.
2. Abra o ficheiro diretamente ou aceda a **Menu do NVDA → Ferramentas → Loja de extras → Instalar de fonte externa** e selecione o ficheiro transferido.
3. Confirme o pedido de instalação e reinicie o NVDA quando solicitado.
4. Prima **NVDA+Shift+Alt+L** para começar.

Para o remover mais tarde: **Menu do NVDA → Ferramentas → Loja de extras → Extras instalados → Lattes2Orcid → Remover**.

## 4. Comandos e atalhos de teclado

| Atalho | Categoria | Ação |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Abre o seletor de ficheiros para escolher o XML do Lattes. |

> **Nota.** Em versões anteriores o atalho era **NVDA+L**, que no esquema de teclado *Laptop* do NVDA é o comando nativo para ler a linha atual. O atalho foi alterado para **NVDA+Shift+Alt+L** para evitar este conflito. Pode definir qualquer outro gesto em **Menu do NVDA → Preferências → Definir comandos → Lattes2Orcid**.

## 5. Utilização passo a passo

1. Exporte o XML do seu Currículo Lattes a partir da plataforma Lattes do CNPq e guarde-o no seu computador (por exemplo `4629884576807167.xml`).
2. Prima **NVDA+Shift+Alt+L**. Abre-se a caixa de diálogo de seleção de ficheiro.
3. Escolha o ficheiro XML e prima **Enter**.
4. O extra anuncia `A converter Lattes para ORCID...` e trabalha em segundo plano.
5. Ao terminar, são criados três ficheiros **na mesma pasta do XML**:

| Ficheiro | Conteúdo |
|---|---|
| `<nome>_publicacoes.bib` | BibTeX com as publicações (importar em ORCID Works) |
| `<nome>_orcid_afiliacoes.xml` | XML ORCID 3.0 com Education e Employment |
| `<nome>_guia_orcid.html` | Guia HTML acessível para preencher manualmente |

6. O NVDA anuncia `Concluído: N publicações, M afiliações.` e apresenta um relatório com o número de entradas e o caminho de cada ficheiro, perguntando se pretende abrir a pasta. Escolha **Sim** para a abrir no Explorador do Windows.

### 5.1 Exemplo com um currículo real

Com o XML `4629884576807167.xml` (7 publicações, 6 formações e 8 vínculos profissionais), o extra cria:

- `4629884576807167_publicacoes.bib` — 7 entradas BibTeX (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 formações e 8 vínculos profissionais;
- `4629884576807167_guia_orcid.html` — o guia com os mesmos dados.

> **Dica.** O ficheiro `.bib` refere o próprio nome no guia HTML (por exemplo `4629884576807167_publicacoes.bib`), para que não haja dúvidas sobre qual o ficheiro a selecionar no ORCID.

### 5.2 O que é convertido para BibTeX

| Produção Lattes | Tipo BibTeX |
|---|---|
| Artigo em periódico | `@article` |
| Trabalho em evento (atas) | `@inproceedings` |
| Capítulo de livro | `@incollection` |
| Livro | `@book` |
| Texto em jornal/revista | `@article` |
| Tese / dissertação | `@phdthesis` / `@mastersthesis` |

Cada entrada inclui título, ano, autores (convertidos para `Apelido, Nome`), periódico/booktitle, volume, número (fascículo ou série), páginas, ISSN, DOI, URL e nota (ISBN, data ou natureza, quando presentes).

> **Nota.** Apenas as produções bibliográficas são convertidas. As produções técnicas (software, patentes, produtos) não estão incluídas nesta versão.

### 5.3 O que entra no XML ORCID e no guia HTML

- **Education:** licenciatura, especialização, mestrado, doutoramento, pós-doutoramento, mestrado profissional — com instituição, curso, ano de início e de fim (vazio quando em curso).
- **Employment:** instituição e função (os campos de preenchimento do Lattes `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` são utilizados por esta ordem; valores sentinela do Lattes como `LIVRE` são ignorados).

> **Nota.** A **interface web** do ORCID não aceita importação de XML para Education e Employment. Utilize o **guia HTML** para os preencher manualmente — o guia lista cada entrada com Organization, Department, Degree/Role, Start e End, prontos a copiar e colar. O XML destina-se à ORCID API e a referência estruturada.

## 6. Configuração

Não existe painel de definições: o extra não tem opções para configurar. O atalho pode ser alterado em **Menu do NVDA → Preferências → Definir comandos → Lattes2Orcid**.

## 7. Privacidade

O extra funciona offline: lê apenas o XML selecionado e grava os três ficheiros junto a ele. Não se liga à internet nem envia dados para lado nenhum.

## 8. Resolução de problemas

- **"Selecione o ficheiro XML do Lattes"** — a caixa de diálogo abriu vazia; certifique-se de que o ficheiro XML está guardado no disco.
- **"Nenhuma entrada encontrada no XML."** — o ficheiro não é um XML de Currículo Lattes ou não contém produções bibliográficas/afiliações; confirme a exportação na plataforma Lattes.
- **"Erro de conversão. Verifique o registo."** — o XML está corrompido ou a pasta não tem permissão de escrita; consulte os detalhes no registo do NVDA (**Menu do NVDA → Ferramentas → Ver registo**).
- **"Não é possível escrever em disco neste modo."** — o NVDA está em modo seguro ou não consegue escrever com a configuração atual; efetue a operação na sessão normal.
- **O atalho não responde** — confirme o gesto em **Definir comandos** e verifique se o extra está ativado.
- **No ORCID as entradas aparecem como "outros trabalhos"** — é precisamente esse o motivo do extra: importe o `.bib` apenas em **Works** e preencha Education/Employment manualmente com o guia HTML.

## 9. Histórico de versões

### 1.0.0

- Lançamento inicial.
- Converte o XML do Lattes em BibTeX (publicações), XML ORCID 3.0 (education/employment) e um guia HTML acessível.
- Tratamento de ISSN e DOI, filtragem de sentinelas do Lattes, suporte para pós-doutoramento e mestrado profissional.
- Interface e manual traduzidos para 17 idiomas.

## 10. Licença

GPL v2 — a mesma licença do NVDA.

## 11. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
