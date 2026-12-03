// A clock for someone who lives the day backwards.
const notes = {
  23: "un-eating dinner",
  18: "walking home, backwards",
  12: "un-eating lunch",
  9: "forgetting the morning news",
  7: "getting ready for bed",
};

let secondsLeft = 24 * 60 * 60 - 1;

function pad(n) {
  return String(n).padStart(2, "0");
}

function tick() {
  const h = Math.floor(secondsLeft / 3600);
  const m = Math.floor((secondsLeft % 3600) / 60);
  const s = secondsLeft % 60;
  const line = `${pad(h)}:${pad(m)}:${pad(s)}`;
  if (m === 59 && s === 59 && notes[h]) {
    console.log(`${line}  (${notes[h]})`);
  } else {
    console.log(line);
  }
  if (h === 6 && m === 0 && s === 0) {
    console.log("Dawn. Good night.");
    clearInterval(timer);
  }
  secondsLeft -= 1;
}

const timer = setInterval(tick, 1000);
