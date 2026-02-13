const readline = require('readline');

// Создаем интерфейс для чтения ввода
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

let goodbyeCounter = 0;

console.log("ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?!");

function getRandomYear() {
  return Math.floor(Math.random() * (1950 - 1930 + 1)) + 1930;
}

function askQuestion() {
  rl.question('> ', (userInput) => {
    if (!userInput) {
      askQuestion();
      return;
    }
    
    const isAllUpperCase = userInput === userInput.toUpperCase();
    
    if (isAllUpperCase) {
      if (userInput === "ПОКА!") {
        goodbyeCounter++;
        
        if (goodbyeCounter === 3) {
          console.log("ДО СВИДАНИЯ, МИЛЫЙ!");
          rl.close();
          return;
        } else {
          const randomYear = getRandomYear();
          console.log(`НЕТ, НИ РАЗУ С ${randomYear} ГОДА!`);
        }
      } else {
        goodbyeCounter = 0;
        const randomYear = getRandomYear();
        console.log(`НЕТ, НИ РАЗУ С ${randomYear} ГОДА!`);
      }
    } else {
      goodbyeCounter = 0;
      console.log("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!");
    }
    
    // Продолжаем диалог
    askQuestion();
  });
}

// Начинаем диалог
askQuestion();         