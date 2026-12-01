from fastapi import APIRouter,Depends,HTTPException
from schema import BlogCreate,BlogDisplay
from db.database import get_db
from sqlalchemy.orm import Session
from models import DbBlog
from typing import List

router = APIRouter(
    prefix="/blogs",
    tags=["Blogs"]
)

#POST
@router.post("",response_model=BlogDisplay)
def create_blog(blog:BlogCreate,db:Session = Depends(get_db)):
    
    new_blog = DbBlog(
        title=blog.title,
        content = blog.contnet
        )
    
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

#GET
@router.get("",response_model=List[BlogDisplay])
def get_all_blogs(db:Session = Depends(get_db)):
    blogs = db.query(DbBlog).all()
    return blogs
    
    
#GET - Single
@router.get("/{id}",response_model=BlogDisplay)
def get_blog(id:int, db:Session = Depends(get_db)):
    blog = db.query(DbBlog).filter(DbBlog.id == id).first()
    
    if not blog:
     raise HTTPException(status_code=404,detail="Blog Not Found")
 
    return blog

#PUT
@router.put("/{id}")
def update_blog(id:int,blog:BlogCreate, db:Session = Depends(get_db)):
    ext_blog = db.query(DbBlog).filter(DbBlog.id == id).first()
    
    if not ext_blog:
        raise HTTPException(status_code=404,detail="Blog Not Found")
    
    ext_blog.title = blog.title
    ext_blog.content = blog.contnet
    
    db.commit()
    db.refresh(ext_blog)
    return ext_blog

#DELETE
@router.delete("/{id}")
def delete_blog(id:int, db:Session = Depends(get_db)):
    blog = db.query(DbBlog).filter(DbBlog.id == id).first()
    
    if not blog:
        raise HTTPException(status_code=404,detail="Blog Not Found")
    
    db.delete(blog)
    db.commit()
    
    return {"message": "Blog deleted Succesfully!"}
