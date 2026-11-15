(* Cubic labelled coefficient and rational inner summation. *)
directory=DirectoryName[$InputFileName];
Clear[a,b,c,h];
bracket=1+
    a*b/((a+b)*(a+b+1))+
    a*c/((a+c)*(a+c+1))+
    b*c/((b+c)*(b+c+1))+
    a*b*c/(h*(h+1))*(1/(a+b+1)+1/(a+c+1)+1/(b+c+1));
summand=288/(h-1)^2*
    (a-1)/(a*(a+1))*(b-1)/(b*(b+1))*(c-1)/(c*(c+1))*bracket^2;
summand=ReplaceAll[summand,c->h-a-b]//Together;
apart=TimeConstrained[Apart[summand,b],60,$Failed];
Put[apart,FileNameJoin[{directory,"inner-apart.wl"}]];
Print["Apart leaf count: ",LeafCount[apart]];
If[apart=!=$Failed,
    inner=TimeConstrained[
        Sum[apart,{b,2,h-a-2},Assumptions->Element[{a,h},Integers]&&a>=2&&h>=a+4],
        120,$Failed
    ];
    Put[inner,FileNameJoin[{directory,"inner-sum.wl"}]];
    Print["Inner sum leaf count: ",LeafCount[inner]];
];
