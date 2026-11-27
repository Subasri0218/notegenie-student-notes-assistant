
const chatArea = document.getElementById("chatArea");
const notesInput = document.getElementById("notesInput");
const questionInput = document.getElementById("questionInput");
const welcomeScreen = document.getElementById("welcomeScreen");

// Display a message in the chat
function addMessage(message, sender) {
    const messageElement = document.createElement("div");

    messageElement.classList.add("message");

    if (sender === "user") {
        messageElement.classList.add("user-message");
    } else {
        messageElement.classList.add("bot-message");
    }

    // textContent prevents entered text from being treated as HTML
    messageElement.textContent = message;

    chatArea.appendChild(messageElement);
    chatArea.scrollTop = chatArea.scrollHeight;
}


// Send an action to the Python backend
async function sendRequest(action, text = "") {
    try {
        const response = await fetch("/process", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                action: action,
                text: text
            })
        });

        if (!response.ok) {
            throw new Error("Server returned an error.");
        }

        const data = await response.json();

        addMessage(data.response, "bot");

    } catch (error) {
        addMessage(
            "Unable to connect to the server. Please check whether Flask is running.",
            "bot"
        );

        console.error(error);
    }
}


// Hide the welcome screen when chatting starts
function startChat() {
    if (welcomeScreen) {
        welcomeScreen.style.display = "none";
    }
}


// Add notes
async function addNotes() {
    const notes = notesInput.value.trim();

    if (!notes) {
        alert("Please enter your study notes first.");
        return;
    }

    startChat();

    addMessage("I added my study notes.", "user");

    await sendRequest("add", notes);

    notesInput.value = "";
}


// Perform an action
async function performAction(action) {
    startChat();

    const actionNames = {
        summary: "Summarize my notes",
        points: "Show important points",
        quiz: "Generate revision questions",
        view: "View my notes"
    };

    addMessage(actionNames[action], "user");

    await sendRequest(action);
}


// Ask a question
async function askQuestion() {
    const question = questionInput.value.trim();

    if (!question) {
        alert("Please enter a question.");
        return;
    }

    startChat();

    addMessage(question, "user");

    await sendRequest("ask", question);

    questionInput.value = "";
}


// Clear the conversation
function clearChat() {
    chatArea.innerHTML = `
        <div class="welcome-screen" id="welcomeScreen">
            <div class="welcome-icon">✦</div>
            <h1>Welcome to NoteGenie</h1>
            <p>Your personal study assistant. Add your notes and let's start learning!</p>
        </div>
    `;
}


// Allow Enter key to send a question
questionInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        event.preventDefault();
        askQuestion();
    }
});
