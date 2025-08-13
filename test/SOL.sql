CREATE TABLE EMPLOYEES (
sno integer  primary key,
phone integer,
name TEXT not NUll, 
email VARCHAR(20) not null,
salary integer,
dept text not null
); 
insert into employees values(1, 9876543,'John Doe','john@example.com',30000,'Sales'); 
insert into employees values(2, 9123456,'Ava', 'ava45@gmail.com',42000,'Sales'); 
insert into employees values(3, 9881236,'Prem','pravag8@gmail.com', 50000,'Accounts'); 
select * from employees where salary > 40000; 
--update employees set salary = 55000 where name = 'John Do'; 
--delete * from employee where email = 'john@example.com';
--select * from employee order by salary desc limit 3;
--select * from employees e1 join employees e2 on e1.dept = e2.dept;s