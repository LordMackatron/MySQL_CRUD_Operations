create_teacher_table = """
create table teacher(
teacher_id int primary key,
first_name varchar(100) not null,
last_name varchar(100) not null,
language_1 varchar(3) not null,
dob date,
tax_id int unique,
phone_no varchar(20)
);
"""

create_client_table = """
create table client(
client_id int primary key,
client_name varchar(50) not null,
address varchar(60) not null,
industry varchar(60)
);
"""

create_participant_table = """
create table participant(
participant_id int primary key,
first_name varchar(50) not null,
last_name varchar(50) not null,
phone_no varchar(20),
client int
);
"""

create_course_table = """
create table course(
course_id INT PRIMARY KEY,
course_name VARCHAR(40) NOT NULL,
language VARCHAR(3) NOT NULL,
level VARCHAR(2),
course_length_weeks INT,
start_date DATE,
in_school BOOLEAN,
teacher INT,
client INT
);
"""