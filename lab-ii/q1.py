n=int(input("how many numbers you want to enter?"))
movies=[]
for i in range(n):
    name=input(f"enter name of movie {i+1} name:")
    rating=float(input(f"enter rating for {name}:"))
    movies.append((name,rating))

total=sum(
    r
    for name,
    r in movies
)    
average=total/len(movies)

highest_movie=max(
    movies,key=lambda x:x[1])

above_average_movies=[
    name
    for name,
    r in movies
    if r>average]
print("\n---MOvies Ratings report---")
print(f"average rating:{average}")

print(f"highest rated movie:{highest_movie[0]} with rating {highest_movie[1]}")
print("movies with above average ratings:")
for movie in above_average_movies:
    print(f"-{movie}")