# Smart Study Map 📚

A full-stack application for managing study rooms and resources, built with FastAPI (Python) backend and Streamlit frontend.

## 🏗️ Project Structure

```
smart_study_map/
├── backend/
│   ├── main.py          # FastAPI application with all endpoints
│   ├── models.py        # SQLAlchemy database models
│   ├── schemas.py       # Pydantic schemas for API validation
│   ├── database.py      # Database configuration and session management
│   ├── crud.py          # CRUD operations for rooms
│   └── seed.py          # Sample data generation
├── frontend/
│   └── streamlit_user.py # User-facing Streamlit app
├── streamlit_admin.py   # Admin dashboard Streamlit app
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- VS Code (recommended)
- Git (optional)

### Installation & Setup

1. **Clone or download the project**
   ```bash
   # If using git
   git clone <repository-url>
   cd smart_study_map
   
   # Or simply navigate to the project directory
   cd smart_study_map
   ```

2. **Create a virtual environment**
   ```bash
   # On Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the backend server**
   ```bash
   uvicorn backend.main:app --reload
   ```
   
   The API will be available at: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

5. **Start the frontend applications** (in separate terminal windows)
   
   **User Interface:**
   ```bash
   streamlit run frontend/streamlit_user.py
   ```
   
   **Admin Interface:**
   ```bash
   streamlit run streamlit_admin.py
   ```

## 🔧 API Endpoints

### Health Check
- `GET /health` - Returns API status

### Rooms Management
- `GET /rooms` - List all rooms
- `POST /rooms` - Create a new room
- `GET /rooms/{id}` - Get a specific room
- `PUT /rooms/{id}` - Update a room
- `DELETE /rooms/{id}` - Delete a room

### Admin
- `POST /admin/generate-sample-data` - Generate sample rooms

## 📱 Frontend Applications

### User Interface (`frontend/streamlit_user.py`)
- View all available study rooms
- Search and filter rooms by name
- Filter by capacity range
- Clean, user-friendly interface
- Real-time data from the API

### Admin Interface (`streamlit_admin.py`)
- Complete room management (CRUD operations)
- Generate sample data with one click
- View all rooms in a data table
- Add new rooms with form validation
- Edit existing rooms
- Delete rooms with confirmation
- Error handling for API connectivity

## 🗄️ Database

The application uses SQLite with SQLAlchemy ORM. The database file (`smart_study_map.db`) will be created automatically when you first run the backend.

### Room Model
- `id`: Primary key (auto-increment)
- `name`: Room name (required)
- `capacity`: Maximum number of people (required)
- `resources`: Available resources/amenities (optional)

## 🛠️ Development

### Running in Development Mode

1. **Backend (FastAPI)**
   ```bash
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Frontend (Streamlit)**
   ```bash
   # User interface
   streamlit run frontend/streamlit_user.py --server.port 8501
   
   # Admin interface
   streamlit run streamlit_admin.py --server.port 8502
   ```

### API Testing

You can test the API using:
- **Interactive docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **curl** or **Postman**

Example API calls:
```bash
# Health check
curl http://localhost:8000/health

# Get all rooms
curl http://localhost:8000/rooms

# Create a new room
curl -X POST "http://localhost:8000/rooms" \
     -H "Content-Type: application/json" \
     -d '{"name": "New Study Room", "capacity": 6, "resources": "WiFi, Whiteboard"}'

# Generate sample data
curl -X POST "http://localhost:8000/admin/generate-sample-data"
```

## 🎯 Features

### Backend (FastAPI)
- ✅ RESTful API with automatic OpenAPI documentation
- ✅ SQLite database with SQLAlchemy ORM
- ✅ CORS middleware for frontend integration
- ✅ Pydantic schemas for request/response validation
- ✅ Error handling and HTTP status codes
- ✅ Sample data generation endpoint

### Frontend (Streamlit)
- ✅ Responsive user interface
- ✅ Real-time data fetching from API
- ✅ Search and filtering capabilities
- ✅ Admin dashboard with full CRUD operations
- ✅ Error handling for API connectivity issues
- ✅ Modern UI with icons and styling

## 🔍 Troubleshooting

### Common Issues

1. **"Backend API is not running" error**
   - Make sure the FastAPI server is running on port 8000
   - Check if the backend process is active: `ps aux | grep uvicorn`

2. **Database errors**
   - Delete `smart_study_map.db` and restart the backend
   - The database will be recreated automatically

3. **Port conflicts**
   - Change ports in the commands if 8000, 8501, or 8502 are in use
   - Update the `API_BASE_URL` in the frontend files if needed

4. **Import errors**
   - Make sure you're in the correct directory
   - Verify the virtual environment is activated
   - Reinstall requirements: `pip install -r requirements.txt`

### Logs and Debugging

- **Backend logs**: Check the terminal where uvicorn is running
- **Frontend logs**: Check the terminal where streamlit is running
- **API testing**: Use the interactive docs at http://localhost:8000/docs

## 📝 Usage Examples

### Adding a New Room (Admin)
1. Open the admin interface
2. Go to "Add Room" tab
3. Fill in room details
4. Click "Add Room"

### Finding a Study Room (User)
1. Open the user interface
2. Use the search bar to find rooms by name
3. Adjust capacity filters as needed
4. View room details and resources

### Generating Sample Data
1. Open the admin interface
2. Click "Generate Sample Data" in the sidebar
3. Wait for confirmation
4. Refresh to see the new rooms

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

---

**Happy Studying! 📚✨**
