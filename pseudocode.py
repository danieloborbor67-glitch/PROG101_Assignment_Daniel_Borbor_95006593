Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> BEGIN
... DECLARE start, destination, again AS String
... DECLARE found AS Boolean
... DECLARE i AS Integer
... DECLARE routeStart[3], routeDest[3] AS String
... DECLARE routeFare[3] AS Integer
... SET routeStart[0] = “Lumley”, routeDest[0] = “Kissy”, routeFare[0] = 10
... SET routeStart[1] = “Wellington”, routeDest[1] = “Lumley”, routeFare[1] = 8
... SET routeStart[2] = “Kissy”, routeDest[2] = “Wellington”, routeFare[2] = 12
... DO
... DISPLAY “WELCOME TO PASSENGERS TRANSPORTATION SYSTEM (PTIS)”
... DISPLAY “Enter starting point”
... INPUT start
... DISPLAY “Enter your destination”
... INPUT destination
... WHILE start = “” OR destination = “” DO
... DISPLAY “Missing information, please enter again”
... DISPLAY “Enter starting point”
... INPUT start
... DISPLAY “Enter your destination”
... INPUT destination
... END WHILE
... SET found = FALSE
... FOR i = 0 TO 2 DO
... IF routeStart[i] = start AND routeDest[i] = destination THEN
... SET found = TRUE
... DISPLAY “Route: ”, routeStart[i], “ to ”, routeDest[i], “ Fare: ”, routeFare[i]
... END IF
... END FOR
... IF found = FALSE THEN
... DISPLAY “No routes found”
... END IF
... DISPLAY “Search again? (Y/N)”
... INPUT again
... WHILE again != “N” AND again != “n”
... DISPLAY “Goodbye”
