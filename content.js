// This is the only file you need to edit.

// ---------- About you ----------
const me = {
  name: "Londyn Brohman",
  intro: "I'm a student at Carleton University, looking for a co-op or internship. You can run my projects right on this page.",

  // Leave a link as "" and it won't show up.
  email: "",
  github: "https://github.com/londyn-brohman",
  linkedin: "",   // "https://www.linkedin.com/in/your-name"
  resume: "",     // "resume.pdf" (put the PDF next to this file)

  // The words that float inside the bubbles. Keep them short.
  bubbles: ["C", "Java", "{ }", "01", "&&", "</>", "*ptr", "++", "!=", "[ i ]", ";"],
};

// ---------- Your projects ----------
// To add one, copy a whole { ... } block, paste it at the top of the list,
// and change the text. The site shows them in this order.
// Anything you leave as "" or [] won't show up.
const projects = [
  {
    title: "Canada Crossing",
    finished: "November 2025, updated January 2027",
    madeFor: "COMP 1405 at Carleton University",
    about: "A text adventure where you lead five tourists on a winter road trip across Canada. You pick the route, buy supplies and try to reach the far side of the country with at least one tourist alive.",
    highlights: [
      "11 destinations connected like a real map, with distances worked out from their coordinates",
      "Random events that use up your supplies, and tourists who die when you run out",
      "My own square root function, built with a binary search because the math module wasn't allowed",
    ],
    madeWith: ["Python", "Pygame"],
    run: "projects/canada-crossing/index.html",  // the page that opens when someone presses Run
    caption: "Quick start skips the setup and puts you straight on the road.",   // shows under the picture
    preview: "projects/canada-crossing/preview.png",   // a screenshot (.png, .jpg, .gif) or a video (.mp4)
    code: "https://github.com/londyn-brohman/londyn-brohman.github.io/blob/main/projects/canada-crossing/game.py",
  },
];
