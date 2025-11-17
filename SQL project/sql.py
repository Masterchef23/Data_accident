import sqlite3

# def get_db_connection():
#     """
#     Establishes and returns a connection to the SQLite database.
#     """
#     try:
#         conn = sqlite3.connect('accident_data_v1.0.0_2023.db')
#         return conn
#     except sqlite3.Error as e:
#         print(f"Error connecting to database: {e}")
#         return None

# Example usage:
# conn = get_db_connection()
# if conn:
#     print("Successfully connected to the database.")
#     # You would put your SQL operations here
#     conn.close()



    # import sqlite3
    

def run_query():
    """
    Connects to the database, executes the query, and prints the results.
    """
    conn = None
    try:
        # Step 1: Connect to the SQLite database
        # This will work because the database file is in the same folder as this script.
        conn = sqlite3.connect('C:\\Accident data\\Data Analysis Assignment\\accident_data_v1.0.0_2023.db')
        cursor = conn.cursor()

    #      vehicle types and accident counts.
        query = """
        SELECT
           T1.vehicle_type,
           COUNT(T2.accident_index) AS total_accidents
        FROM
            vehicle AS T1
        JOIN
            accident AS T2 ON T1.accident_index = T2.accident_index
        GROUP BY
            T1.vehicle_type
        ORDER BY
           total_accidents DESC;
        """

    #      Execute the query
    #     cursor.execute(query)

    #     # Step 4: Fetch all the results
    #     results = cursor.fetchall()

    #     # Step 5: Print the results in a formatted table
    #     print("Vehicle Type          | Total Accidents")
    #     print("----------------------|----------------")
    #     for row in results:
    #         vehicle_type = row[0]
    #         total_accidents = row[1]
    #         print(f"{vehicle_type:<21}| {total_accidents}")

    # except sqlite3.Error as e:
    #     print(f"An error occurred: {e}")
    # finally:
    #     # Step 6: Ensure the connection is closed
    #     if conn:
    #         conn.close()
    #         print("\nDatabase connection closed.")

     # --- QUERY 1: Accidents by Hour of the Day ---
    #     print("--- Accidents by Hour of the Day ---")
    #     hour_query = """
    #     SELECT
    #         CAST(strftime('%H', time) AS INTEGER) AS hour_of_day,
    #         COUNT(*) AS total_accidents
    #     FROM
    #         accident
    #     GROUP BY
    #         hour_of_day
    #     ORDER BY
    #         hour_of_day;
    #     """
    #     cursor.execute(hour_query)
    #     hour_results = cursor.fetchall()
    #     print("Hour of Day | Total Accidents")
    #     print("------------|----------------")
    #     for row in hour_results:
    #         hour, count = row
    #         print(f"{hour:>10} | {count}")

    #     # --- QUERY 2: Accidents by Day of the Week ---
    #     print("\n--- Accidents by Day of the Week ---")
    #     day_query = """
    #     SELECT
    #         day_of_week,
    #         COUNT(*) AS total_accidents
    #     FROM
    #         accident
    #     GROUP BY
    #         day_of_week
    #     ORDER BY
    #         day_of_week;
    #     """
    #     cursor.execute(day_query)
    #     day_results = cursor.fetchall()
        
    #     # A simple mapping for better readability (SQLite's day_of_week is 1-indexed)
    #     day_names = {1: 'Sunday', 2: 'Monday', 3: 'Tuesday', 4: 'Wednesday', 5: 'Thursday', 6: 'Friday', 7: 'Saturday'}
        
    #     print("Day of Week | Total Accidents")
    #     print("------------|----------------")
    #     for row in day_results:
    #         day_num, count = row
    #         day_name = day_names.get(day_num, 'Unknown')
    #         print(f"{day_name:<11}| {count}")

    # except sqlite3.Error as e:
    #     print(f"An error occurred: {e}")
    # finally:
    #     if conn:
    #         conn.close()
    #         print("\nDatabase connection closed.")

        # DEFINE THE MOTORCYCLE CODES
       
        
    #     # --- Main Query for Motorbike Accidents by Hour and Day ---
    #     print("\n--- Motorbike Accidents by Hour and Day of Week (By Code) ---")

    #     # The query uses '?' placeholders. The number of '?' should match the number of codes in the tuple.
    #     query = """
    #     SELECT
    #         T1.vehicle_type,
    #         T2.day_of_week,
    #         CAST(strftime('%H', T2.time) AS INTEGER) AS hour_of_day,
    #         COUNT(T2.accident_index) AS total_accidents
    #     FROM
    #         vehicle AS T1
    #     JOIN
    #         accident AS T2 ON T1.accident_index = T2.accident_index
    #     WHERE
    #         T1.vehicle_type IN (?, ?, ?)
    #     GROUP BY
    #         T1.vehicle_type, T2.day_of_week, hour_of_day
    #     ORDER BY
    #         T1.vehicle_type, T2.day_of_week, hour_of_day;
    #     """

    #     # The codes are passed as a tuple to the execute method.
    #     cursor.execute(query, motorcycle_codes)
    #     results = cursor.fetchall()

    #     # A simple mapping for better readability
    #     day_names = {1: 'Sunday', 2: 'Monday', 3: 'Tuesday', 4: 'Wednesday', 5: 'Thursday', 6: 'Friday', 7: 'Saturday'}

    #     print("Vehicle Code | Day of Week | Hour | Total Accidents")
    #     print("-------------|-------------|------|----------------")
    #     for row in results:
    #         vehicle_type_code, day_num, hour, count = row
    #         day_name = day_names.get(day_num, 'Unknown')
    #         print(f"{vehicle_type_code:<12} | {day_name:<11} | {hour:<4} | {count}")

    # except sqlite3.Error as e:
    #     print(f"An error occurred: {e}")
    # finally:
    #     if conn:
    #         conn.close()
    #         print("\nDatabase connection closed.")

    #     print("\n--- Pedestrian Accidents by Day and Hour of Week ---")

    #     # The query uses a WHERE clause to filter for pedestrian casualties.
    #     # The casualty_class code for a pedestrian is typically 3.
    #     query = """
    #     SELECT
    #         T1.day_of_week,
    #         CAST(strftime('%H', T1.time) AS INTEGER) AS hour_of_day,
    #         COUNT(T1.accident_index) AS total_accidents
    #     FROM
    #         accident AS T1
    #     JOIN
    #         casualty AS T2 ON T1.accident_index = T2.accident_index
    #     WHERE
    #         T2.casualty_class = 3
    #     GROUP BY
    #         T1.day_of_week, hour_of_day
    #     ORDER BY
    #         T1.day_of_week, hour_of_day;
    #     """

    #     cursor.execute(query)
    #     results = cursor.fetchall()

    #     # A simple mapping for better readability
    #     day_names = {1: 'Sunday', 2: 'Monday', 3: 'Tuesday', 4: 'Wednesday', 5: 'Thursday', 6: 'Friday', 7: 'Saturday'}

    #     print("Day of Week | Hour | Total Accidents")
    #     print("------------|------|----------------")
    #     for row in results:
    #         day_num, hour, count = row
    #         day_name = day_names.get(day_num, 'Unknown')
    #         print(f"{day_name:<11} | {hour:<4} | {count}")

    # except sqlite3.Error as e:
    #     print(f"An error occurred: {e}")
    # finally:
    #     if conn:
    #         conn.close()
    #         print("\nDatabase connection closed.")


# Run the main function
if __name__ == "__main__":
    run_query()