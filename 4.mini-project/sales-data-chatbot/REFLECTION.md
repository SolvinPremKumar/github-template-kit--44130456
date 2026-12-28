# Project Reflection

## AI-05 – Sales Data Q&A Chatbot

**Student Name:** Solvin Prem Kumar

### 1. Introduction

Developing the Sales Data Q&A Chatbot was a valuable learning experience. The main objective of this project was to create an AI-powered application that allows users to interact with sales data through natural-language questions.

Throughout the development process, I gained practical experience in Python programming, data analysis, AI integration, prompt engineering, application development, and project deployment.

### 2. What I Learned

This project helped me understand how different technologies can work together to develop a practical AI application.

Some of the important concepts I learned include:

- Using Python to develop an application.
- Using Pandas to load, process, and analyze structured datasets.
- Building interactive applications using Streamlit.
- Integrating an external AI service through an API.
- Using Large Language Models to understand natural-language questions.
- Validating structured JSON responses before executing operations.
- Managing project files and dependencies.

### 3. Experience with AI Tools

I used AI assistance during different stages of project development.

AI tools helped me understand programming concepts, improve code structure, troubleshoot errors, develop prompt templates, and prepare project documentation.

However, I also learned the importance of reviewing AI-generated code rather than accepting every suggestion without checking it.

This experience helped me understand how AI can be used as a development assistant while keeping responsibility for testing and verifying the final implementation.

### 4. Understanding Prompt Engineering

One of the most interesting parts of this project was learning about prompt engineering.

I understood that the quality and structure of a prompt can influence how an AI model responds.

I worked with three main prompt templates:

- Query Planning: Converts natural-language questions into structured JSON instructions.
- Answer Explanation: Explains results calculated by Pandas.
- Follow-up Questions: Generates relevant questions based on the available dataset.

I also explored instructions for dataset validation and unsupported questions.

I learned that prompts should clearly define the expected output format, available information, constraints, and handling of unsupported requests.

### 5. Use of Python and Pandas

Python was used as the main programming language for developing the application.

Pandas played an important role in processing the sales dataset and performing calculations.

The application uses Pandas to execute operations based on validated query plans rather than depending on the AI model to calculate numerical results directly.

For example, revenue is calculated using:

**Revenue = Units × Unit Price**

This helped me understand the importance of separating AI-based interpretation from actual data processing.

### 6. Challenges Faced During Development

I encountered several technical challenges while working on this project.

**Python Environment Configuration**

Setting up the Python environment and creating a virtual environment required troubleshooting. I also worked with different Python versions before successfully setting up the project environment.

**Dependency Management**

Installing and managing packages such as Streamlit, Pandas, Groq, and python-dotenv helped me understand Python package management.

**AI API Integration**

Working with the Groq API introduced me to external API integration and the importance of handling model responses correctly.

**Structured JSON Responses**

Since the application depends on structured query plans, handling JSON responses and validating their structure was an important development consideration.

**Git and GitHub**

I encountered repository synchronization and Git rebase issues while updating project files. Working through these situations improved my understanding of version control and repository management.

**Deployment**

Deploying the application using Streamlit Community Cloud helped me understand the relationship between a local development environment, GitHub repository, dependencies, and deployment configuration.

### 7. Testing and Debugging

Testing and debugging were important parts of the development process.

I inspected application code, checked project documentation, verified Git changes, and worked on handling JSON decoding errors and general exceptions.

I also learned that a successful deployment does not automatically mean every application feature works correctly.

During local testing, I verified the chatbot's natural-language query handling, Pandas calculations, AI-generated explanations, and follow-up question generation. During the review, the deployed application was accessible, but its live AI response was not independently confirmed.

Further testing of AI-generated responses, query validation, calculations, and follow-up questions is important to ensure reliable application behaviour.

### 8. GitHub and Deployment Experience

I used Git and GitHub to manage project changes and maintain the source code repository.

I learned how to:

- Check repository status.
- Stage modified and new files.
- Create meaningful commits.
- Push updates to GitHub.
- Synchronize local and remote branches.
- Resolve repository synchronization issues.

I also gained experience deploying a Streamlit application through Streamlit Community Cloud.

### 9. Future Improvements

There are several improvements I would like to explore in future versions:

- Support for uploading different sales datasets.
- More advanced data visualizations.
- Additional analytical operations.
- Improved error messages and user guidance.
- Better handling of unexpected AI responses.
- More comprehensive automated testing.
- Improved application interface and user experience.

### 10. Conclusion

Overall, this project helped me connect concepts from Python programming, data analysis, and artificial intelligence in a practical application.

I gained a better understanding of how Large Language Models can be combined with traditional programming tools to build useful applications.

I also learned that software development involves more than writing code. Testing, debugging, documentation, version control, and deployment are equally important.

This project has increased my interest in software development and encouraged me to continue learning about AI-powered applications and programming.

**Personal Takeaway:**

The most important lesson I learned is that AI can make development easier, but understanding the code, verifying results, and solving problems independently remain essential skills for becoming a good software developer.
