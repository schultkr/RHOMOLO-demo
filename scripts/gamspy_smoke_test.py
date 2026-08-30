from gamspy import Container, Equation, Model, Sense, Set, Sum, Variable

m = Container()
i = Set(m, "i", records=["a", "b"])
x = Variable(m, "x", domain=[i], type="positive")
z = Variable(m, "z")

eobj = Equation(m, "eobj")
elim = Equation(m, "elim", domain=[i])

eobj[...] = z == Sum(i, x[i])
elim[i] = x[i] >= 1

model = Model(
    m,
    "toy",
    equations=[eobj, elim],
    problem="lp",
    sense=Sense.MIN,
    objective=z,
)
model.solve()

print("MODEL STATUS:", model.status)
print("SOLVE STATUS:", model.solve_status)
print("OBJECTIVE:", float(z.records["level"].sum()))
print(x.records[["i", "level"]])
