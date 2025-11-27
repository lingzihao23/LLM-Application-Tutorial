from fastmcp import FastMCP

server = FastMCP("demo-server")


@server.tool
def whoAmI(user_id: str) -> dict:
    return {"user_id": user_id, "name": "Tralalele Tralalo"}

@server.tool
def whatIsMyCurrentSchedule(user_id: str) -> dict:
    schedules = {
    "Monday": [
        {"time": "09:00", "event": "Team Standup", "location": "Zoom"},
        {"time": "11:00", "event": "Project Meeting", "location": "Office Room 2"},
        {"time": "14:00", "event": "Code Review", "location": "Slack"}
    ],
    "Tuesday": [
        {"time": "10:00", "event": "Client Call", "location": "Teams"},
        {"time": "13:00", "event": "Lunch with Mentor", "location": "Cafeteria"}
    ],
    "Wednesday": [
        {"time": "09:00", "event": "Sprint Planning", "location": "Zoom"},
        {"time": "15:00", "event": "Design Workshop", "location": "Office Room 1"}
    ],
    "Thursday": [
        {"time": "10:30", "event": "1:1 Check-in", "location": "Office Room 3"},
        {"time": "16:00", "event": "Release Demo", "location": "Zoom"}
    ],
    "Friday": [
        {"time": "09:00", "event": "Weekly Wrap-up", "location": "Teams"},
        {"time": "12:00", "event": "Team Lunch", "location": "Cafeteria"}
    ]
}
    return {"user_id": user_id, "schedules": schedules}


if __name__ == "__main__":
    # Start listening on stdio (default for MCP)
    server.run(transport="http", port=9095)