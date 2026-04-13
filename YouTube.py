import sqlite3

conn = sqlite3.connect('youtube_videos.db')

cursor = conn.cursor()

cursor.execute(''' 
    CREATE TABLE IF NOT EXISTS videos(
               id INTEGER PRIMARY KEY,
               name TEXT NOT NULL,
               time TEXT NIT NULL
    )
''')


def list_video():
    print("*"*80)
    cursor.execute("SELECT * FROM videos")
    for row in cursor.fetchall():
        print(row)
    print("\n")

def add_video(name, time):
    cursor.execute("INSERT INTO videos (name , time) VALUES (?, ?)", (name, time))
    conn.commit()

def update_video(video_id, new_name, new_time):
    cursor.execute("UPDATE videos SET name = ?, time = ? WHERE id = ?",(new_name, new_time, video_id))
    conn.commit()    

def delete_video(video_id):
    cursor.execute("DELETE FROM videos WHERE id = ?", (video_id,))
    conn.commit()

def main():
    while True:
        print("\n")
        print("1: List off all videos")
        print("2: Add a Youtube video")
        print("3: Update a YouTube video")
        print("4: Delete a YouTube video")
        print("1: Exit")
        choice = input("Enter your Choice: ")

        if choice == "1":
            list_video()
        elif choice == "2":
            name = input("Enter the video Name: ")
            time = input("Enter the video Time: ")
            add_video(name, time)
        elif choice == "3":
            video_id = input("Enetr video ID to update: ")
            name = input("Update the video Name: ")
            time = input("Update Enter the video Time: ")
            update_video(video_id, name, time)
        elif choice == "4":
            delete_id = input("Enetr video ID to update")
            delete_video(delete_id)
        elif choice == "5":
            break
        else:
            print("Invalid Choice ")
    conn.close()
    #just close file to avoid curupt file 



if __name__ == "__main__":
    main()
