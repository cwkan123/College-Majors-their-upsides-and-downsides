print("Hello! Welcome to my program. The point of this program is to educate others, particularly high school students, about work-related issues within different career paths. Knowing the work-related issues in an industry is like knowing the weather before stepping outside the house. You know what to expect and it prepares you for the challenges ahead.")

print()

start = input("Are you ready to start? ").lower().strip()

while start not in ["yes", "no"]:
    start = input("Please enter yes or no: ").lower().strip()

if start == "no":
    print("Come back when you're ready!")
    exit()

print("Let's start!")
print()

majors = ["Finance", "Nursing", "Computer Science"]

while True:
    print("Majors you can learn about:")
    for m in majors:
        print("–", m)
    print()

    major_choice = input("Choose a major to learn about: ").strip().lower()

    while major_choice not in [m.lower() for m in majors]:
        major_choice = input("Please enter one of the majors provided: ").strip().lower()

    if major_choice == "finance":
        finance_paths = ["Investment Banking", "Corporate Finance", "Private Equity", "Asset Management", "Wealth Management"]
        print("Typical paths within finance include:")
        print()
        for i in finance_paths:
            print("-", i)
        print()
        print("From the outside, there seems like a lot of reasons to choose finance as a career: high pay, transferable skills, and prestige. A lot of the skills you learn in finance can be applied to almost anything – it can even help you with starting your own business. In addition, finance is known for its high starting salaries and big bonuses, which is huge draws for financial stability and long-term wealth. Behind all this, the industry is full of work-related challenges. While it varies from role to role, many of the jobs in finance are characterized by: ")
        finance_issues = ["Long hours (average: 50-70 hours/week, extremes: 70-100+ hours/week)", "High stress/performance pressure", "Extremely competitive culture", "Internal Politics"]
        for i in finance_issues:
            print("-", i)
        print()
        more_finance = input("Would you like to learn about how this affects employees? ").lower().strip()
        print()
        while more_finance != "yes" and more_finance != "no":
            more_finance = input("Please enter yes or no: ").lower().strip()

        if more_finance == "yes":
            print()
            print("Sure! The excessive amount of hours people in finance work has detrimental effects on their physical and mental health. A research from the American Heart Association shows that \"working 49 or more hours each week was linked to a 70% greater likelihood of having masked hypertension and 66% greater likelihood of having sustained hypertension- elevated blood pressure readings...\" In short, long hours are directly correlated to serious cardiovascular stress, even if people seem fine. Long work hours also leads to chronic fatigue and a poor work-life balance, which can harm personal relationships, and lead to the feeling of burnout.")
            print()
            print("Finance is known to have an extremely competitive culture, and this has a big mental toll on finance professionals. The competitive culture leaves employees constantly anxious with the fear of falling behind, afraid of asking questions, and overall susceptible to feelings of isolation. In Korea, \"finance workers face intense competition and high demands for achievement, increasing their susceptibility to feelings of isolation\" (Lee et al.). The competitive culture creates an environment where an individual's authentic self is rarely revealed, and this often puts on a strain on employee relationships.")
        elif more_finance == "no":
            print()
            print("Okay! Let's return to the main menu.\n")
            continue

    elif major_choice == "nursing":
        nursing_paths = ["Medical-Surgical", "Intensive Care Unit (ICU)", "Emergency Room (ER)"]
        print("Typical paths within nursing include:")
        print()
        for i in nursing_paths:
            print("-", i)
        print()
        nursing_issues = ["Chronic Understaffing", "High Rates of Burnout", "Emotional and Psychological Stress"]
        print("Nurses are the backbone of our healthcare system as patients are under their direct care. It's often chosen as a career due to the career's meaningful impact, job stability, and hands-on, active work environment. This is a good career choice for those who dislike desk jobs, want everyday at work to look at a little different, and find meaning in helping others. Nurses are one of the most in-demand professions, creating great job stability. Unfortunately, their role faces a lot of systemic issues, and has a lot of exposure to trauma and death. A few examples of their work-related issues are:")
        print()
        for i in nursing_issues:
            print("-",i)
        print()
        more_nursing = input("Would you like to learn about how this affects employees? ").lower().strip()
        print()
        while more_nursing != "yes" and more_nursing != "no":
            more_nursing = input("Please enter yes or no: ").lower().strip()

        if more_nursing == "yes":
            print("As of now, there is a large shortage of nurses across the country. According to a Health Workforce analysis, \"there is a projected shortage of 78,610 full-time equivalent (FTE) RNs in 2025 and a shortage of 63,720 FTE RNs in 2030.\" This is attributed to factors such as restricted nursing program enrollments, an aging workforce, and high stress and low job satisfaction.")
            print()
            print("Chronic understaffing is a key driver in burnout within healthcare workers – it requires nurses to take on unrealistic workloads. Burnout can have serious impacts on both of one’s personal and professional life, with some consequences being \"decreased job satisfaction, absenteeism, turnover in personnel\" as well as feelings of \"unhappiness, anxiety, depression, isolation, substance abuse, frictional and broken relationships and divorce\" (De Hert 9).")
        elif more_nursing == "no":
            print("Okay! Let's return to the main menu.\n")
            continue

    elif major_choice == "computer science":
        computer_science_paths = ["Software Engineer (SWE)", "Data Scientist", "Machine Learning Engineer (ML)", "DevOps"]
        print()
        print("Typical paths within computer science include:")
        print()
        for i in computer_science_paths:
            print("-",i)

        cs_issues = ["Stagnant Entry-Level Job Market", "Excessive Workload", "Rapid Skill Obsolescence & Skill Gaps", "Company Resource & Budget Constraints", "Job Market Volatility"]
        print()
        print("People often choose to study Computer Science because it offers high salaries, a huge variety of career paths, and flexible work. People that obtain a degree in CS can choose to go into software engineering, data science, AI development, and much more. These jobs often offer remote or hybrid options, and flexible hours – good for those who value work-life balance. To top it off, the field offers one of the highest starting salaries with strong long-term earnings potential. The websites we use are created by software engineers. Python, the programming language in which this program is being written in, is heavily used by software engineers. Back then, a computer science degree practically guaranteed a job. Now, the market is heavily oversaturated with entry-level talent, and some of the work-related issues within the computer science field include:")
        print()
        for i in cs_issues:
            print("-",i)
        print()
        more_cs = input("Would you like to learn about how this affects employees? ").lower().strip()
        print()
        while more_cs != "yes" and more_cs != "no":
            more_cs = input("Please enter yes or no: ").lower().strip()
        if more_cs == "yes":
            print("Of course! Computer science was once seen as a safe career choice, but graduates within the field are currently facing one of the highest unemployment rates among all majors. Based on 2023 data from the Federal Reserve Bank of New York, \"computer science graduates are facing unemployment rates of 6.1% to 7.5%\", 7th out of 74 majors listed. This is attributed to companies using \"AI adoption as justification to reduce hiring\" (Final Round AI) and tech company layoffs causing increased competition between experienced developers and fresh grads for the few remaining positions. This also puts pressure on current employees to constantly upskill to avoid losing their job.")
            print()
            print("Hundreds of thousands of tech jobs were eliminated in recent years, with \"over 100,000 tech workers losing jobs in 2025, following over 150,000 layoffs in 2024\" (Final Round AI). Mass tech layoffs are often a consequence of a slow economy, and payroll is often their biggest cost. A Skillsoft report says that \"42% of IT leaders say their budgets will remain the same in the coming year\" and \"44% report an expected increase.\" This constrained budget leads to an excessive workloads for the remaining employees, often leading to high burnout and turnover.")
        elif more_cs == "no":
            print("Okay! Let's return to the main menu.\n")
            continue

    print()
    another_major = input("Would you like to explore another major? (yes/no) ").lower().strip()
    print()
    while another_major not in ["yes", "no"]:
        another_major = input("Please enter yes or no: ").lower().strip()

    if another_major == "no":
        print("Thanks for using the program! I hope you learned something. This is my Works Cited:")
        print("\n WORKS CITED\n")
        works_cited = """
        Finance

        Lee, Yu Min, and Hyoung-Ryoul Kim. “Performance Pressure and Mental Health among Finance Workers in Korea: A Cross-Sectional Study.” Epidemiology and Health, 7 Nov. 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC10876446/.

        Spitz, Darcy. “Long Work Hours at the Office Linked to Both Regular and Hidden High Blood Pressure.” EurekAlert!, 19 Dec. 2019. https://www.eurekalert.org/news-releases/834363.
        
        Nursing

        AACN. “Nursing Shortage Fact Sheet.” AACN, www.aacnnursing.org/news-data/fact-sheets/nursing-shortage. Accessed 2 Dec. 2025.

        De Hert, Stefan. “Burnout in Healthcare Workers: Prevalence, Impact and Preventative
        Strategies.” Taylor & Francis, 28 Oct. 2020, www.tandfonline.com/doi/full/10.2147/LRA.S240564.
        
        Computer Science
        
        “The Labor Market for Recent College Graduates.” FEDERAL RESERVE BANK of NEW YORK - Serving the Second District and the Nation - FEDERAL RESERVE BANK of NEW YORK, 2023, www.newyorkfed.org/research/college-labor-market#--:explore:outcomes-by-major.

        Loizos, Connie. “The Computer Science Dream Has Become a Nightmare.” Yahoo! Finance, Yahoo!, 10 Aug. 2025, finance.yahoo.com/news/computer-science-dream-become-nightmare-185942789.html.

        Olson, Alec. “The Top 10 Challenges It Teams Face This Year.” Skillsoft, 7 May 2024, www.skillsoft.com/blog/the-top-10-challenges-it-teams-face.

        Saini, Kaustubh, and Jaya Muvania. “Computer Science Graduates Face Worst Job Market in Decades.” Final Round AI, 18 Aug. 2025, www.finalroundai.com/blog/computer-science-graduates-face-worst-job-market-in-decades.
        """
        print(works_cited)

        break





