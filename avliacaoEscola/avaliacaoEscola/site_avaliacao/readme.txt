2️⃣ Explicação das partes principais

event.preventDefault()

Impede o envio automático do formulário quando o botão é clicado.

Permite mostrar o alert antes de enviar a nota.

document.querySelector('input[name="avaliacao"]:checked')

Seleciona o radio que está marcado.

Retorna null se nenhum estiver selecionado.

nota

Recebe o value do radio selecionado (1 a 10).

alert()

Mostra uma mensagem modal padrão do navegador com a nota registrada.

document.getElementById("avaliacaoForm").submit()

Envia o formulário manualmente para o Django depois que o usuário fecha o alert.

getElementById pega o form pelo ID.

.submit() é o método que dispara o envio.

3️⃣ Fluxo completo

Usuário clica no botão de submit.

mostrarAlerta(event) é chamado.

O envio é pausado (preventDefault).

O JS verifica qual radio está selecionado e guarda na variável nota.

Aparece o alert("Nota registrada: X").

Usuário clica em OK → formulário é enviado para o Django.