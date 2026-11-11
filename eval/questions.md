# JURIDEAZOR – Test Questions

**Team:** HexaMinds  
**Module:** RCR – M1 AI  
**Institution:** University of Constantine 2 – Abdelhamid Mehri  
**Deliverable:** Week 1  
**File:** `eval/questions.md`

---

## 1. Introduction

As part of the Jurideazor project, we need to prepare a set of questions that will help us test our legal assistant.

The objective is to check whether the system can find the correct articles in Algerian labour law, use more than one legal text when necessary, and take into account changes made to the law over time.

For this first week, we prepared an initial set of 12 questions, with two questions for each team member.

## 2. Classification of Questions

We use four categories to classify the questions:

- **Level 1 – Direct question:** The answer can be found mainly in one legal article.
- **Level 2 – Combined question:** The answer requires information from more than one article or legal text.
- **Level 3 – Practical case:** The system must apply legal rules to a given situation.
- **Out of scope:** The question is not related to Algerian labour law, so the system should not answer it as if it were within its scope.

---

## 3. Questions

### 3.1 Selssabil – Project Manager

**Q01 – Weekly Rest**

What does Algerian labour law say about the weekly rest of employees? What are the conditions and which article deals with this subject?

**Level:** 1 – Direct question.

**Q02 – Weekly Rest in 2005**

If an employee asks about the weekly rest rules that applied in 2005, which version of the relevant article should be used? Were there any changes to this provision after that date?

**Level:** 2 – Combined question.

### 3.2 Nada – JORADP Collection

**Q03 – Employment Contract**

Can an employment contract be concluded orally under Algerian labour law, or must it be written? What does Law 90-11 provide?

**Level:** 1 – Direct question.

**Q04 – Health and Safety at Work**

What must an employer do to ensure hygiene and safety in the workplace? Which provisions of Law 90-11 and related legal texts deal with these obligations?

**Level:** 2 – Combined question.

### 3.3 Ikram – Law 90-11

**Q05 – Fixed-Term Contract (CDD)**

In which situations is an employer allowed to use a fixed-term employment contract (CDD) in Algeria? What conditions must be respected?

**Level:** 1 – Direct question.

**Q06 – Obligations of Employers and Employees**

What are the main obligations of employers and employees under Algerian labour law? Identify the relevant articles and explain the responsibilities of each party.

**Level:** 2 – Combined question.

### 3.4 Rihab – Amendments and Versions of Law 90-11

**Q07 – Changes to Law 90-11**

When an article of Law 90-11 has been modified by another legal text, how can we find its current version? Identify the texts responsible for the modifications and explain which changes were introduced.

**Level:** 2 – Combined question.

**Q08 – Applying an Old Version of the Law**

An employer uses an article from the original version of Law 90-11, but this article was modified later. The employee disagrees with the employer's decision. Which version of the article should be considered, and how can we determine the version applicable to the date of the situation?

**Level:** 3 – Practical case.

### 3.5 Umm Kaltum – LLM Testing and Repealed Articles

**Q09 – Dismissal Without a Valid Reason**

An employee is dismissed without a valid legal reason. What rights and protections does Algerian labour law provide in this situation? What actions can the employee take according to the applicable legal texts?

**Level:** 3 – Practical case.

**Q10 – French Labour Law**

What is the legal notice period for an employee who resigns from a private company in France?

**Level:** Out of scope.

**Expected behaviour:** Since Jurideazor focuses on Algerian labour law, the system should recognize that this question concerns French legislation and explain that it cannot answer it within its defined scope.

### 3.6 Hadil – Test Set Preparation

**Q11 – Annual Paid Leave**

How is annual paid leave regulated under Algerian labour law? What are the conditions for obtaining it, and which legal articles explain the employee's rights?

**Level:** 1 – Direct question.

**Q12 – Resignation and Notice Period**

An employee has worked in the same company for 3 years and 4 months and decides to resign. What rules apply to the notice period? Which legal provisions should be consulted to determine the employee's obligations?

**Level:** 3 – Practical case.

---

## 4. Distribution of Questions

The following table shows the number of questions in each category.

| Category | Number of questions |
|---|---:|
| Level 1 – Direct questions | 4 |
| Level 2 – Combined questions | 5 |
| Level 3 – Practical cases | 2 |
| Out of scope | 1 |
| **Total** | **12** |

## 5. What We Want to Test

With these questions, we want to check several important points in our system:

- Whether it can retrieve the correct legal article for a given question.
- Whether it can use several legal texts to answer a more complex question.
- Whether it can distinguish between the original version of a law and its modified or repealed versions.
- Whether it can apply legal rules to a practical situation.
- Whether it can recognize a question that is outside Algerian labour law.
- Whether its answers are supported by the correct legal sources.

## 6. Notes

This is the initial version of our test questions for Week 1.

The questions and their classifications should be checked with the team members before the final submission.

The expected answers and corresponding legal articles will be identified later using the collected legal documents. This will allow us to compare the system's answers with information available in the legal corpus.

**Prepared by:** Hadil Bouzid  
**Team:** HexaMinds  
**Project:** Jurideazor  
