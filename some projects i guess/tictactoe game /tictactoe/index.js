const cells = document.querySelectorAll(".cell");
const statusText = document.querySelector("#statusText");
const restartBtn = document.querySelector("#restartBtn");

const winConditions = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
];

let options = ["", "", "", "", "", "", "", "", ""];
let currentPlayer = "x";
let running = false;

document.addEventListener("DOMContentLoaded", () => {
    initializeGame();
});

function initializeGame() {
    cells.forEach(cell => cell.addEventListener("click", cellClicked));
    restartBtn.addEventListener("click", restartGame);
    statusText.textContent = `${currentPlayer}'s turn`;
    running = true;
}

function cellClicked() {
    const cellIndex = this.getAttribute("cellIndex");

    if (options[cellIndex] !== "" || !running) {
        return; // Prevent further moves if the cell is occupied or the game is over
    }

    updateCell(this, cellIndex);
    checkWinner(); // Check for a winner before changing the player
    if (running) {
        changePlayer(); // Only change the player if the game is still running
    }
}

function updateCell(cell, index) {
    options[index] = currentPlayer; // Update the options array
    cell.textContent = currentPlayer; // Display the current player's symbol in the cell
}

function changePlayer() {
    currentPlayer = (currentPlayer == "x") ? "o" : "x"; // Switch between "x" and "o"
    statusText.textContent =(`${currentPlayer}'s turn`)
}

function checkWinner() {
    let roundWon = false;

    for (let i = 0; i < winConditions.length; i++) {
        const condition = winConditions[i];
        const cellA = options[condition[0]];
        const cellB = options[condition[1]];
        const cellC = options[condition[2]];

        if (cellA !== "" && cellA === cellB && cellA === cellC) {
            roundWon = true;
            break;
        }
    }

    if (roundWon) {
        statusText.textContent = `${currentPlayer} wins!`;
        running = false; //turns game off 
    } else if (!options.includes("")) {
        statusText.textContent = "It's a draw!";
        running = false;
    }
}

function restartGame() {
   currentPlayer = "x";
   options = ["", "", "", "", "", "", "", "", ""];
   statusText.textContent = `${currentPlayer}'s turn`;
   cells.forEach(cell => cell.textConntent = "");
   // for each cell we  will take that cell update the text content and update it to empty space 
   running = true;
}