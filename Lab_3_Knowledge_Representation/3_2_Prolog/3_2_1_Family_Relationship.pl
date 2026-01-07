%Prolog program to implement family relationship. 
% Gender 
male(ram). 
male(shyam). 
female(sita). 
female(gita). 
% Parent relationships 
parent(ram, shyam). 
parent(sita, shyam). 
parent(shyam, gita). 
% Rules 
mother(M, C) :- 
    parent(M, C), 
    female(M). 
father(F, C) :- 
    parent(F, C), 
    male(F). 
child(C, P) :- 
    parent(P, C).