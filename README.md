# 🏥 Simulador do Protocolo de Manchester

## 📘 Descrição do Projeto
Este projeto implementa um **Simulador do Protocolo de Manchester** em **Python**, desenvolvido como parte da **Segunda Avaliação da disciplina “Estrutura de Dados”**.  

O sistema realiza a **triagem de pacientes** por meio de uma **árvore de decisão**, classificando cada paciente conforme o **nível de urgência médica** e organizando-os em **filas independentes (FIFO)** de acordo com a cor atribuída.

Cada cor segue a padronização oficial do **Protocolo de Manchester**:

| Cor | Classificação
|------|----------------
| 🔴 **Vermelho** | Emergência
| 🟠 **Laranja** | Muito urgente
| 🟡 **Amarelo** | Urgente
| 🟢 **Verde** | Pouco urgente
| 🔵 **Azul** | Não urgente
---

## 🧠 Funcionalidades Principais

### 🩺 1. Cadastrar paciente
- O sistema conduz uma **entrevista baseada em árvore de decisão**, apresentando perguntas que levam a uma classificação final.  
- Cada resposta (`s` ou `n`) define o caminho percorrido na árvore até alcançar a cor correspondente.  
- O paciente é então **adicionado à fila da cor obtida**.

### 📣 2. Chamar paciente
- O sistema **chama o próximo paciente** seguindo a ordem de prioridade:  
  🔴 Vermelho → 🟠 Laranja → 🟡 Amarelo → 🟢 Verde → 🔵 Azul.  
- Sempre é atendido **o paciente mais urgente disponível**.

### 📊 3. Mostrar status das filas
- Exibe o **número de pacientes** em cada fila.  
- (Versões aprimoradas podem listar também os nomes cadastrados).

### 🚪 0. Sair
- Encerra o programa de forma segura.