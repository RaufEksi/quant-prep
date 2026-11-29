-- https://leetcode.com/problems/combine-two-tables/
-- Not: Allen'ın adresi yok, JOIN onu düşürüyor, LEFT JOIN tutuyor.
SELECT p.firstName, p.lastName, a.city, a.state
FROM Person p
LEFT JOIN Address a ON p.personId = a.personId;
