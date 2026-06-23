--servidor 

const https = require("https");

https.get("https://playwright.azureedge.net", (res) => {
  console.log("Status:", res.statusCode);
}).on("error", console.error);


-- verificar como baixar dependências de projetos usando o proxy da empresa
-- verificar se é possível desativar o antivírus para instalar as dependencias
-- não está sendo possível executar o comando playwright install para instalação dos browsers 
-- o site que o playwright utiliza para download de dependencias é barrado pelo proxy da empresa

-> node tenta acessar o site do playwright + tls não autorizado = erro
-> node tenta acessar o site do playwright - tls não autorizado = sucesso


