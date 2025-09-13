# 🛍️ Mini eCommerce – Sistema de Controle de Vendas

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)  
[![MySQL](https://img.shields.io/badge/MySQL-8.0-blue?logo=mysql)](https://www.mysql.com/)  
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)  

> Projeto de portfólio: mini eCommerce com banco de dados MySQL e dados fictícios gerados em Python. Ideal para treinar SQL, integrações e manipulação de dados.

---

## 💡 Sobre o Projeto

Este é um **sistema simplificado de controle de vendas** que permite:  

- Cadastrar **clientes** e seus dados de contato.  
- Gerenciar **produtos** com categorias e preços.  
- Registrar **pedidos**, vinculados a clientes.  
- Registrar **itens de pedidos** com quantidade e preço unitário.  
- Calcular automaticamente o **valor total de cada pedido**.  
- Popular o banco com **dados fictícios** usando Python e Faker.  

O projeto é ideal para fins de **aprendizado, portfólio e testes de SQL**.

---

## 🗂️ Estrutura do Banco de Dados

**Tabelas:**

| Tabela         | Principais Campos |
|----------------|-----------------|
| `clientes`     | id_cliente, nome, email, telefone, cidade |
| `produtos`     | id_produto, nome, categoria, preco |
| `pedidos`      | id_pedido, id_cliente, data_pedido, valor_total |
| `itens_pedido` | id_item, id_pedido, id_produto, quantidade, preco_unitario |

---

## ⚙️ Tecnologias

- **Banco de dados:** MySQL  
- **Linguagem:** Python 3  
- **Bibliotecas:** [Faker](https://faker.readthedocs.io/)  

---

## 🚀 Como Rodar o Projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/mini-ecommerce.git
cd mini-ecommerce
exit ()
