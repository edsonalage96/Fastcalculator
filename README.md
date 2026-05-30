# FastCalculator - Calculadora Web com Bloco de Notas Integrado

O FastCalculator e uma aplicacao web interativa e moderna desenvolvida em Python utilizando a biblioteca Reflex. O projeto une a logica estruturada de operacoes matematicas com o desenvolvimento frontend focado na experiencia do utilizador (UX/UI), apresentando uma calculadora grafica com um Bloco de Notas dinamicamente integrado ao lado.

---

## Funcionalidades Pro

- **Interface Grafica Web Completa**: Desenvolvida inteiramente em Python e compilada para uma interface React/Next.js fluida.
- **Bloco de Notas (Historico)**: Um painel lateral persistente que regista de forma automatica cada equacao resolvida e o seu resultado para posterior consulta.
- **Seguranca de Dados (Filtro Estrito)**: Substituicao da execucao livre de strings por uma verificacao estrita de caracteres validos (apenas numeros e operadores matematicos), impedindo a injecao de codigo malicioso.
- **Botoes com Cores Inteligentes**: Organizacao visual intuitiva (Limpar em Vermelho, Backspace em Amarelo, Operadores em Azul e Resultado em Verde) para agilizar o uso.
- **Tecla Backspace (<-)**: Permite corrigir pequenos erros de digitacao sem a necessidade de reiniciar todo o calculo.

---

## Tecnologias Utilizadas

- **Python 3.x**
- **Reflex Framework**: Framework de alto desempenho para a criacao de aplicacoes web full-stack utilizando apenas Python.
- **Git e GitHub**: Para o controlo de versao profissional e alojamento definitivo do projeto.

---

## Como Instalar e Usar

1. **Clonar o repositorio**:
   ```bash
   git clone https://github.com
   cd FastCalculator
   ```

2. **Instalar as dependencias**:
   ```bash
   python -m pip install reflex
   ```

3. **Inicializar e Executar o Servidor Web**:
   ```bash
   python -m reflex run
   ```
   Abra o seu navegador de internet no endereco fornecido pelo terminal (geralmente `http://localhost:3000`) para interagir com o website.

---
Desenvolvido com o proposito de consolidar o desenvolvimento web nativo em Python, interfaces graficas reativas assentes em estados (State Management) e boas praticas de seguranca de software.
