# 📊 Finanças - Controlo Financeiro Pessoal

Uma aplicação web moderna para controlo financeiro pessoal, desenvolvida com Firebase e Stripe.

## 🚀 Funcionalidades

### Core (Gratuito)
- ✅ Dashboard com visão geral das finanças
- ✅ Gestão de transações (receitas e despesas)
- ✅ Controlo de cartões de crédito
- ✅ Gestão de contas bancárias
- ✅ Gráficos e relatórios básicos
- ✅ Autenticação segura

### Premium
- 🔥 Relatórios avançados e análises
- 🔥 Exportação de dados
- 🔥 Categorização automática
- 🔥 Alertas personalizados
- 🔥 Suporte prioritário

## 🛠️ Tecnologias

- **Frontend**: HTML5, CSS3 (Tailwind), JavaScript ES6+
- **Backend**: Firebase (Authentication, Firestore, Cloud Functions)
- **Pagamentos**: Stripe
- **Hospedagem**: Firebase Hosting

## 📋 Pré-requisitos

- Node.js 18+
- Conta Firebase
- Conta Stripe (para pagamentos)

## ⚙️ Instalação

### 1. Clone o repositório
```bash
git clone <seu-repositorio>
cd FINANCE
```

### 2. Configure o Firebase
```bash
npm install -g firebase-tools
firebase login
firebase init
```

### 3. Configure as variáveis de ambiente
```bash
# Copie o arquivo de exemplo
cp config.example.js config.js

# Edite config.js com suas chaves
```

### 4. Instale as dependências do backend
```bash
cd functions
npm install
cd ..
```

### 5. Configure os segredos do Firebase
```bash
firebase functions:secrets:set STRIPE_SECRET_KEY
firebase functions:secrets:set STRIPE_WEBHOOK_SECRET
```

### 6. Deploy das funções
```bash
firebase deploy --only functions
```

## 🔧 Configuração

### Firebase
1. Crie um projeto no [Firebase Console](https://console.firebase.google.com)
2. Ative Authentication (Email/Password)
3. Crie um banco Firestore
4. Copie as configurações para `config.js`

### Stripe
1. Crie uma conta no [Stripe](https://stripe.com)
2. Obtenha suas chaves de API
3. Configure os webhooks para: `https://your-domain.com/stripeWebhook`
4. Copie as chaves para `config.js`

### Configuração de Segurança
- ✅ Chaves sensíveis em arquivo separado (`config.js`)
- ✅ Arquivo `config.js` adicionado ao `.gitignore`
- ✅ Validação de entrada no backend
- ✅ Tratamento de erros centralizado
- ✅ Autenticação obrigatória para funções sensíveis

## 🚀 Deploy

### Desenvolvimento Local
```bash
# Inicie o servidor local
python -m http.server 8000

# Acesse: http://localhost:8000/finance.html
```

### Produção
```bash
# Deploy para Firebase Hosting
firebase deploy --only hosting
```

## 📁 Estrutura do Projeto

```
FINANCE/
├── docs/
│   └── PRD.md                 # Documento de requisitos
├── functions/
│   ├── index.js              # Cloud Functions
│   ├── package.json          # Dependências do backend
│   └── node_modules/         # Dependências instaladas
├── testsprite_tests/         # Testes automatizados
├── finance.html              # Aplicação principal
├── config.js                 # Configurações (NÃO COMMITAR)
├── config.example.js         # Exemplo de configuração
├── firebase.json             # Configuração Firebase
├── .gitignore               # Arquivos ignorados pelo Git
└── README.md                # Este arquivo
```

## 🔒 Segurança

### Implementado
- ✅ Chaves sensíveis em arquivo separado
- ✅ Validação de entrada no backend
- ✅ Autenticação obrigatória
- ✅ Tratamento de erros centralizado
- ✅ HTTPS obrigatório
- ✅ Validação de webhooks Stripe

### Recomendações Adicionais
- 🔄 Implementar rate limiting
- 🔄 Adicionar logs de auditoria
- 🔄 Implementar backup automático
- 🔄 Configurar monitoramento de performance

## 🧪 Testes

### Executar Testes
```bash
cd testsprite_tests
python -m pip install -r requirements.txt
python comprehensive_analysis.py
```

### Tipos de Teste
- ✅ Testes estruturais (HTML/CSS)
- ✅ Testes funcionais (JavaScript)
- ✅ Testes de compatibilidade
- ✅ Testes de segurança
- ✅ Testes de performance

## 📊 Monitoramento

### Métricas Implementadas
- ✅ Logs de erro centralizados
- ✅ Tracking de eventos (Google Analytics)
- ✅ Monitoramento de performance
- ✅ Alertas de erro

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Suporte

- 📧 Email: suporte@financas.com
- 💬 Discord: [Link do servidor]
- 📖 Documentação: [Link da documentação]

## 🎯 Roadmap

### Próximas Funcionalidades
- [ ] App mobile (React Native)
- [ ] Integração com bancos portugueses
- [ ] IA para categorização automática
- [ ] Relatórios fiscais
- [ ] Backup automático na nuvem

---

**Desenvolvido com ❤️ para simplificar o controlo financeiro pessoal**
