# AI Data Analyst Agent

Build an AI data analyst agent in plain Python that writes and runs SQL to answer your questions. No frameworks.

This is the **final code** from my YouTube video. Want to build it yourself? Use the `starter` branch and follow along with the video.

📺 Video: https://youtu.be/OVh9Of64zMg

## Run it

1. Install the packages:
   ```
   pip install -r requirements.txt
   ```
2. Add your key to a `.env` file:
   ```
   ANTHROPIC_API_KEY=your-key-here
   ```
3. Create the database:
   ```
   python setup_db.py
   ```
4. Start the agent:
   ```
   python agent.py
   ```

## Try asking

- How many customers do we have?
- How many of them are from Bangalore?
- Which customers haven't ordered in the last 45 days?
- How much did they spend in total before that?
- What are the top 5 best-selling products?
- Which one made the most revenue?
- How many orders were cancelled last month?
- Why could that be? Check which products they were.

Type `exit` to quit.

## Want to learn more?

Join my live cohort, where we learn AI engineering together:
https://techwithrathan.com/ai-engineering-live/