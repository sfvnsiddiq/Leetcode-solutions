
delete from Person
where id in
(select  p.id from Person p, Person p2
where p.email=p2.email 
and 
p.id>p2.id)