from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class UserInfo(BaseModel):
    user_name: Optional[str]=None
    age: Optional[int]=None
    address: Optional[str]=None
    password: Optional[str]=None


class ReadUserInfo(BaseModel):
    user_name: Optional[str]=None
    age: Optional[int]=None
    address: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class Books(BaseModel):
    book_id: int
    book_name: Optional[str]=None


class ReadBooks(BaseModel):
    book_id: int
    book_name: Optional[str]=None
    class Config:
        from_attributes = True




class PostUserInfo(BaseModel):
    user_name: Optional[str]=None
    age: Optional[int]=None
    address: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserInfoId(BaseModel):
    id: int = Field(...)
    user_name: Optional[str]=None
    age: Optional[int]=None
    address: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserInfoIdQueryParams(BaseModel):
    """Query parameter validation for get_user_info_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserInfoIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_info_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBooksGetBookNameIdQueryParams(BaseModel):
    """Query parameter validation for get_books_get_book_name_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
