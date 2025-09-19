// Configuracao do Firebase e Stripe
window.__firebase_config = JSON.stringify({
    apiKey: "AIzaSyA0YT-gqwDnNJ3F3XR6Y8UEDvPJ-5Xa9dI",
    authDomain: "simplifiqueai-c2704.firebaseapp.com",
    projectId: "simplifiqueai-c2704",
    storageBucket: "simplifiqueai-c2704.firebasestorage.app",
    messagingSenderId: "838470592166",
    appId: "1:838470592166:web:a410848c68386ff748f667",
    measurementId: "G-TK1X7JKJQM"
});

// Configuracao Stripe
window.__stripe_config = {
    publishableKey: 'pk_test_51S35HyQQ9Q3ZxGngdI3tkS0OGEbUqLByxEGcPJha3T9c1q4ZmE2PoXlfftjHwrgbsipQBnLgf40q8przajkopsll00vAeACFjS',
    premiumPriceId: 'price_1S7jJ3QQ9Q3ZxGnguly63ULb'
};

// Configuracao Google Gemini AI
window.__gemini_config = {
    apiKey: 'AIzaSyB0UkQvf902XzZNiYVe-ut_CaRrh5h7Oko',
    model: 'gemini-2.0-flash-exp',
    apiUrl: 'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent'
};

console.log("Firebase configurado com sucesso!");
console.log("Projeto: simplifiqueai-c2704");
console.log("API Key configurada");
console.log("Gemini configurado:", window.__gemini_config);
console.log("Configuracao completa carregada!");