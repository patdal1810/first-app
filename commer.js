// 🚀 Welcome to Emoji JavaScript Fun 🎉

console.log("Hello World 🌍✨");

// 👤 User object
const user = {
  name: "Alex 😎",
  age: 20 🎂,
  isOnline: true 🟢
};

// 🎯 Function to greet user
function greetUser(user) {
  console.log(`Hey ${user.name}! 👋🔥`);
  
  if (user.isOnline) {
    console.log("You're online! 💻⚡ Let's gooo 🚀");
  } else {
    console.log("You're offline 😴📴");
  }
}

// 🧠 Call function
greetUser(user);

// 🍕 Favorite foods array
const foods = ["Pizza 🍕", "Burger 🍔", "Ice Cream 🍦"];

// 🔁 Loop through foods
foods.forEach(food => {
  console.log(`I love ${food} ❤️`);
});

// 🎲 Random number generator
const randomNumber = Math.floor(Math.random() * 10) + 1 🎲;

console.log(`Your lucky number is ${randomNumber} 🍀✨`);

// 💥 Simple game
if (randomNumber > 5) {
  console.log("You win! 🏆🔥");
} else {
  console.log("Try again 😅💔");
}