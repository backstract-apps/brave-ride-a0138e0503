from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_user_info(db: Session, raw_data: schemas.PostUserInfo):
    user_name: str = raw_data.user_name
    age: int = raw_data.age
    address: str = raw_data.address
    password: str = raw_data.password

    record_to_be_added = {
        "age": age,
        "address": address,
        "password": password,
        "user_name": user_name,
    }
    new_user_info = models.UserInfo(**record_to_be_added)
    db.add(new_user_info)
    db.commit()
    db.refresh(new_user_info)
    user_info_inserted_record = new_user_info.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_inserted_record": user_info_inserted_record},
    }
    return res


async def get_user_info(db: Session):

    query = db.query(models.UserInfo)

    user_info_all = query.all()
    user_info_all = (
        [new_data.to_dict() for new_data in user_info_all]
        if user_info_all
        else user_info_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_all": user_info_all},
    }
    return res


async def get_user_info_id(db: Session, id: int):

    query = db.query(models.UserInfo)
    query = query.filter(and_(models.UserInfo.id == id))

    user_info_one = query.first()

    user_info_one = (
        (
            user_info_one.to_dict()
            if hasattr(user_info_one, "to_dict")
            else vars(user_info_one)
        )
        if user_info_one
        else user_info_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_one": user_info_one},
    }
    return res


async def put_user_info_id(db: Session, raw_data: schemas.PutUserInfoId):
    id: int = raw_data.id
    user_name: str = raw_data.user_name
    age: int = raw_data.age
    address: str = raw_data.address
    password: str = raw_data.password

    query = db.query(models.UserInfo)
    query = query.filter(and_(models.UserInfo.id == id))
    user_info_edited_record = query.first()

    if user_info_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "address": address,
            "password": password,
            "user_name": user_name,
        }.items():
            setattr(user_info_edited_record, key, value)

        db.commit()

        db.refresh(user_info_edited_record)

        user_info_edited_record = (
            user_info_edited_record.to_dict()
            if hasattr(user_info_edited_record, "to_dict")
            else vars(user_info_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_edited_record": user_info_edited_record},
    }
    return res


async def delete_user_info_id(db: Session, id: int):

    query = db.query(models.UserInfo)
    query = query.filter(and_(models.UserInfo.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_info_deleted = record_to_delete.to_dict()
    else:
        user_info_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_info_deleted": user_info_deleted},
    }
    return res


async def get_books_get_book_name_id(db: Session, id: int):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.book_id == id))

    data = query.first()

    data = (
        (data.to_dict() if hasattr(data, "to_dict") else vars(data)) if data else data
    )

    res = {"status": 200, "message": "Data successfully retrieved.", "data": {}}
    return res
