from flask import request, session
from flask_restful import Resource
from sqlalchemy.exc import IntegrityError
from config import app, db, api
from models import User, Note


def get_current_user():
    """Return the currently logged-in User from session, or None."""
    user_id = session.get("user_id")
    if not user_id:
        return None
    return db.session.get(User, user_id)


# ==================== AUTH ENDPOINTS ====================

class Signup(Resource):
    def post(self):
        data = request.get_json() or {}
        username = (data.get("username") or "").strip()
        password = data.get("password") or ""

        if not username or not password:
            return {"error": "Username and password are required."}, 422

        try:
            user = User(username=username)
            user.password_hash = password
            db.session.add(user)
            db.session.commit()
            session["user_id"] = user.id
            return user.to_dict(), 201
        except IntegrityError:
            db.session.rollback()
            return {"error": "Username already exists."}, 422


class CheckSession(Resource):
    def get(self):
        user = get_current_user()
        if not user:
            return {"error": "Unauthorized"}, 401
        return user.to_dict(), 200


class Login(Resource):
    def post(self):
        data = request.get_json() or {}
        username = (data.get("username") or "").strip()
        password = data.get("password") or ""

        user = User.query.filter_by(username=username).first()
        if not user or not user.authenticate(password):
            return {"error": "Invalid username or password."}, 401

        session["user_id"] = user.id
        return user.to_dict(), 200


class Logout(Resource):
    def delete(self):
        if not session.get("user_id"):
            return {"error": "Unauthorized"}, 401
        session.pop("user_id", None)
        return {}, 204


# ==================== RESOURCE CRUD & PAGINATION ====================

class Notes(Resource):
    def get(self):
        """Return paginated notes owned exclusively by the authenticated user."""
        user = get_current_user()
        if not user:
            return {"error": "Unauthorized"}, 401

        page = request.args.get("page", 1, type=int)
        per_page = request.args.get("per_page", 5, type=int)

        pagination = Note.query.filter_by(user_id=user.id).paginate(
            page=page, per_page=per_page, error_out=False
        )

        return {
            "page": pagination.page,
            "per_page": pagination.per_page,
            "total": pagination.total,
            "total_pages": pagination.pages,
            "items": [note.to_dict() for note in pagination.items],
        }, 200

    def post(self):
        """Create a new note owned by the authenticated user."""
        user = get_current_user()
        if not user:
            return {"error": "Unauthorized"}, 401

        data = request.get_json() or {}
        title = (data.get("title") or "").strip()
        content = (data.get("content") or "").strip()

        if not title or not content:
            return {"error": "Title and content are required."}, 422

        note = Note(title=title, content=content, user_id=user.id)
        db.session.add(note)
        db.session.commit()
        return note.to_dict(), 201


class NoteByID(Resource):
    def patch(self, id):
        """Update a note only if it exists and belongs to the logged-in user."""
        user = get_current_user()
        if not user:
            return {"error": "Unauthorized"}, 401

        note = db.session.get(Note, id)
        if not note:
            return {"error": "Note not found."}, 404
        if note.user_id != user.id:
            return {"error": "Forbidden: cannot modify another user's note."}, 403

        data = request.get_json() or {}
        if "title" in data and str(data["title"]).strip():
            note.title = str(data["title"]).strip()
        if "content" in data and str(data["content"]).strip():
            note.content = str(data["content"]).strip()

        db.session.commit()
        return note.to_dict(), 200

    def delete(self, id):
        """Delete a note only if it exists and belongs to the logged-in user."""
        user = get_current_user()
        if not user:
            return {"error": "Unauthorized"}, 401

        note = db.session.get(Note, id)
        if not note:
            return {"error": "Note not found."}, 404
        if note.user_id != user.id:
            return {"error": "Forbidden: cannot delete another user's note."}, 403

        db.session.delete(note)
        db.session.commit()
        return {}, 204


api.add_resource(Signup, "/signup", endpoint="signup")
api.add_resource(CheckSession, "/check_session", endpoint="check_session")
api.add_resource(Login, "/login", endpoint="login")
api.add_resource(Logout, "/logout", endpoint="logout")
api.add_resource(Notes, "/notes", endpoint="notes")
api.add_resource(NoteByID, "/notes/<int:id>", endpoint="note_by_id")

if __name__ == "__main__":
    app.run(port=5555, debug=True)