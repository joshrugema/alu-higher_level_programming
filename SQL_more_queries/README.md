# SQL - More queries

Users and privileges, table constraints (`NOT NULL`, `DEFAULT`, `UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY`), subqueries, and getting data from several tables at once with `JOIN` and `LEFT JOIN`.

| File | What it does |
|------|--------------|
| 0-privileges.sql | Lists the privileges of user_0d_1 and user_0d_2 |
| 1-create_user.sql | Creates user_0d_1 with all privileges |
| 2-create_read_user.sql | Creates hbtn_0d_2 and user_0d_2 with SELECT only |
| 3-force_name.sql | Table force_name, name can't be null |
| 4-never_empty.sql | Table id_not_null, id defaults to 1 |
| 5-unique_id.sql | Table unique_id, id defaults to 1 and is unique |
| 6-states.sql | Database hbtn_0d_usa and table states |
| 7-cities.sql | Table cities with a foreign key to states |
| 8-cities_of_california_subquery.sql | Cities of California, using a subquery |
| 9-cities_by_state_join.sql | All cities with their state name |
| 10-genre_id_by_show.sql | Shows that have a genre, with genre ids |
| 11-genre_id_all_shows.sql | All shows with genre ids (NULL if none) |
| 12-no_genre.sql | Shows without a genre |
| 13-count_shows_by_genre.sql | Number of shows for each genre |
| 14-my_genres.sql | Genres of Dexter |
| 15-comedy_only.sql | All Comedy shows |
| 16-shows_by_genre.sql | All shows with all their genres |
