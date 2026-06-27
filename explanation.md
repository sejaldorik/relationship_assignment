# Why is a Junction Table Required in a Many-to-Many Relationship?

A many-to-many relationship cannot be implemented directly between two database tables because one record from the first table can be related to multiple records in the second table, and vice versa.

For example, one user can have multiple roles, and one role can be assigned to many users. Similarly, one session can contain multiple questions, and one question can appear in different sessions.

To manage this type of relationship, we use a junction table (also called an association table). The junction table stores the primary keys of both related tables as foreign keys. This creates a proper connection between the two tables without repeating data.

A junction table can also store extra information about the relationship. In this project, the `session_questions` table contains the `question_order` column, which stores the order of questions in a session.

Without a junction table, we would have to store multiple IDs in a single column, which breaks database normalization rules and makes searching, updating, and maintaining data difficult.

Using a junction table keeps the database organized, avoids duplicate data, and makes relationships easier to manage.