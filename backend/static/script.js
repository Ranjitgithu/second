function playGame(playerMove) {
    document.getElementById("loading").classList.remove("hidden");
    document.getElementById("result").innerHTML = "";  

    fetch('/play', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ move: playerMove })
    })
    .then(response => response.json())
    .then(data => {
        setTimeout(() => {
            document.getElementById("loading").classList.add("hidden");
            document.getElementById("result").innerHTML = 
                `✅ You chose: ${data.player_move} <br> 
                 🤖 Computer chose: ${data.computer_move} <br> 
                 🏆 Result: ${data.result}`;
        }, 2000);  // Simulates "thinking" for better interaction
    })
    .catch(error => console.error("Error:", error));
}