# AI Usage Reflection

## AI Tools Used

I used OpenAI's ChatGPT throughout the development of GradeTrack. I used it as a programming assistant to help plan the project, generate code, explain programming concepts, develop automated tests, troubleshoot issues, and prepare documentation.

## How AI Assisted Development

AI assisted me with the following aspects of the project:

- Brainstorming a project idea that was practical and connected to concepts covered in IS 4010.
- Breaking the development process into smaller, manageable steps.
- Organizing the application into separate modules for grade calculations, data storage, and command-line functionality.
- Generating Python functions for weighted averages, letter grades, and required final exam scores.
- Implementing JSON storage and command-line arguments.
- Developing automated tests using pytest.
- Configuring GitHub Actions to run tests automatically.
- Drafting project documentation and explaining development conventions.

Rather than completing the entire project in one step, I worked through each component individually, executed commands in my terminal, and verified the results before continuing.

## Challenges and Errors

One challenge was that the initial development instructions assumed I could use a graphical code editor. Since I was working directly through my terminal, I needed instructions that allowed me to create and modify files without using an external editor.

Another issue occurred when I accidentally pasted example JSON data into the terminal instead of executing a command. The terminal entered a continuation prompt because it interpreted the opening curly brace as part of a shell command. AI helped me identify the issue, exit the prompt, and execute the correct verification commands.

GitHub Actions also produced a deprecation warning related to the Node.js versions used by two workflow actions. Although the workflow completed successfully, the warning demonstrated the importance of reviewing automated build output rather than only checking whether a workflow passed.

These experiences showed me that AI-generated instructions and configurations still require human attention and verification.

## How I Verified AI-Generated Work

I verified the application throughout development by:

- Running individual grade calculation functions and comparing their results with expected mathematical values.
- Confirming that course information could be saved and retrieved from a JSON file.
- Checking that personal grade data was excluded from Git version control.
- Executing command-line operations to verify application behavior.
- Testing invalid inputs, duplicate courses, and course removal.
- Running automated tests after implementing major components.
- Reviewing Git status and commit history.
- Confirming that GitHub Actions successfully executed the automated test suite.

The application reached 34 passing automated tests covering grade calculations, JSON storage, and command-line functionality before the final review.

## Connection to Course Concepts

This project applied several concepts introduced throughout IS 4010, including:

- Python functions and conditional statements.
- Lists and dictionaries.
- Exception handling and input validation.
- Classes and object-oriented programming.
- File handling and JSON serialization.
- Command-line argument parsing.
- Automated testing with pytest.
- Git version control and GitHub Actions.

AI helped connect these individual concepts into a complete application.

## What I Would Do Differently

In a future project, I would establish more detailed functional requirements before beginning implementation. This would help identify potential edge cases earlier and make the development process more efficient.

I would also spend more time attempting implementations independently before requesting AI-generated solutions. Although AI helped accelerate development, independently developing portions of the code would strengthen my programming and debugging skills.

Finally, I would continue using automated tests throughout development rather than relying exclusively on manual testing.

## Final Reflection

AI was a valuable resource for developing GradeTrack, particularly for organizing the project, explaining unfamiliar concepts, and generating test cases. However, successful development still required executing the code, reviewing outputs, identifying problems, and verifying that the application behaved as intended.

This project demonstrated how AI can support software development while reinforcing the importance of human understanding, testing, and accountability.
