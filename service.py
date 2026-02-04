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
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_trip_collaborators_trip_id(
    request: Request, db: Session, trip_id: Union[int, float]
):

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.trip_id == trip_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trip_collaborators_deleted = record_to_delete.to_dict()
    else:
        trip_collaborators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_deleted": trip_collaborators_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_item_costs(request: Request, db: Session):

    query = db.query(models.ItemCosts)

    item_costs_all = query.all()
    item_costs_all = (
        [new_data.to_dict() for new_data in item_costs_all]
        if item_costs_all
        else item_costs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_costs_all": item_costs_all},
    }
    return res


async def get_item_costs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ItemCosts)
    query = query.filter(and_(models.ItemCosts.id == id))

    item_costs_one = query.first()

    item_costs_one = (
        (
            item_costs_one.to_dict()
            if hasattr(item_costs_one, "to_dict")
            else vars(item_costs_one)
        )
        if item_costs_one
        else item_costs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_costs_one": item_costs_one},
    }
    return res


async def put_item_costs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItemCostsId,
):
    id: Union[int, float] = raw_data.id
    item_id: Union[int, float] = raw_data.item_id
    amount: float = raw_data.amount
    is_actual: Union[int, float] = raw_data.is_actual
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ItemCosts)
    query = query.filter(and_(models.ItemCosts.id == id))
    item_costs_edited_record = query.first()

    if item_costs_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "item_id": item_id,
            "is_actual": is_actual,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(item_costs_edited_record, key, value)

        db.commit()

        # db.refresh(item_costs_edited_record)

        item_costs_edited_record = (
            item_costs_edited_record.to_dict()
            if hasattr(item_costs_edited_record, "to_dict")
            else vars(item_costs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_costs_edited_record": item_costs_edited_record},
    }
    return res


async def get_itinerary_items(request: Request, db: Session):

    query = db.query(models.ItineraryItems)

    itinerary_items_all = query.all()
    itinerary_items_all = (
        [new_data.to_dict() for new_data in itinerary_items_all]
        if itinerary_items_all
        else itinerary_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_all": itinerary_items_all},
    }
    return res


async def get_trip_collaborators_trip_id(
    request: Request, db: Session, trip_id: Union[int, float]
):

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.trip_id == trip_id))

    trip_collaborators_one = query.first()

    trip_collaborators_one = (
        (
            trip_collaborators_one.to_dict()
            if hasattr(trip_collaborators_one, "to_dict")
            else vars(trip_collaborators_one)
        )
        if trip_collaborators_one
        else trip_collaborators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_one": trip_collaborators_one},
    }
    return res


async def get_trips(request: Request, db: Session):

    query = db.query(models.Trips)

    trips_all = query.all()
    trips_all = (
        [new_data.to_dict() for new_data in trips_all] if trips_all else trips_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_all": trips_all},
    }
    return res


async def post_trips(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrips,
):
    owner_user_id: Union[int, float] = raw_data.owner_user_id
    name: str = raw_data.name
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: datetime.date = convert_to_datetime(raw_data.end_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "end_date_dt": end_date_dt,
        "created_at_dt": created_at_dt,
        "owner_user_id": owner_user_id,
        "start_date_dt": start_date_dt,
    }
    new_trips = models.Trips(**record_to_be_added)
    db.add(new_trips)
    db.commit()
    # db.refresh(new_trips)
    trips_inserted_record = new_trips.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_inserted_record": trips_inserted_record},
    }
    return res


async def delete_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trips_deleted = record_to_delete.to_dict()
    else:
        trips_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_deleted": trips_deleted},
    }
    return res


async def post_itinerary_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostItineraryItems,
):
    trip_id: Union[int, float] = raw_data.trip_id
    name: str = raw_data.name
    scheduled_time_dt: str = convert_to_datetime(raw_data.scheduled_time_dt)
    item_type: str = raw_data.item_type
    address: str = raw_data.address

    record_to_be_added = {
        "name": name,
        "address": address,
        "trip_id": trip_id,
        "item_type": item_type,
        "scheduled_time_dt": scheduled_time_dt,
    }
    new_itinerary_items = models.ItineraryItems(**record_to_be_added)
    db.add(new_itinerary_items)
    db.commit()
    # db.refresh(new_itinerary_items)
    itinerary_items_inserted_record = new_itinerary_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_inserted_record": itinerary_items_inserted_record},
    }
    return res


async def put_itinerary_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItineraryItemsId,
):
    id: Union[int, float] = raw_data.id
    trip_id: Union[int, float] = raw_data.trip_id
    name: str = raw_data.name
    scheduled_time_dt: str = convert_to_datetime(raw_data.scheduled_time_dt)
    item_type: str = raw_data.item_type
    address: str = raw_data.address

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))
    itinerary_items_edited_record = query.first()

    if itinerary_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "trip_id": trip_id,
            "item_type": item_type,
            "scheduled_time_dt": scheduled_time_dt,
        }.items():
            setattr(itinerary_items_edited_record, key, value)

        db.commit()

        # db.refresh(itinerary_items_edited_record)

        itinerary_items_edited_record = (
            itinerary_items_edited_record.to_dict()
            if hasattr(itinerary_items_edited_record, "to_dict")
            else vars(itinerary_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_edited_record": itinerary_items_edited_record},
    }
    return res


async def delete_itinerary_items_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        itinerary_items_deleted = record_to_delete.to_dict()
    else:
        itinerary_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_deleted": itinerary_items_deleted},
    }
    return res


async def get_itinerary_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    itinerary_items_one = query.first()

    itinerary_items_one = (
        (
            itinerary_items_one.to_dict()
            if hasattr(itinerary_items_one, "to_dict")
            else vars(itinerary_items_one)
        )
        if itinerary_items_one
        else itinerary_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_one": itinerary_items_one},
    }
    return res


async def get_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_one": trips_one},
    }
    return res


async def post_trip_collaborators(
    request: Request,
    db: Session,
    raw_data: schemas.PostTripCollaborators,
):
    trip_id: Union[int, float] = raw_data.trip_id
    user_id: Union[int, float] = raw_data.user_id
    permission_level: str = raw_data.permission_level

    record_to_be_added = {
        "trip_id": trip_id,
        "user_id": user_id,
        "permission_level": permission_level,
    }
    new_trip_collaborators = models.TripCollaborators(**record_to_be_added)
    db.add(new_trip_collaborators)
    db.commit()
    # db.refresh(new_trip_collaborators)
    trip_collaborators_inserted_record = new_trip_collaborators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "trip_collaborators_inserted_record": trip_collaborators_inserted_record
        },
    }
    return res


async def post_item_costs(
    request: Request,
    db: Session,
    raw_data: schemas.PostItemCosts,
):
    item_id: Union[int, float] = raw_data.item_id
    amount: float = raw_data.amount
    is_actual: Union[int, float] = raw_data.is_actual
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "item_id": item_id,
        "is_actual": is_actual,
        "created_at_dt": created_at_dt,
    }
    new_item_costs = models.ItemCosts(**record_to_be_added)
    db.add(new_item_costs)
    db.commit()
    # db.refresh(new_item_costs)
    item_costs_inserted_record = new_item_costs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_costs_inserted_record": item_costs_inserted_record},
    }
    return res


async def put_trip_collaborators_trip_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTripCollaboratorsTripId,
):
    trip_id: Union[int, float] = raw_data.trip_id
    user_id: Union[int, float] = raw_data.user_id
    permission_level: str = raw_data.permission_level

    query = db.query(models.TripCollaborators)
    query = query.filter(and_(models.TripCollaborators.trip_id == trip_id))
    trip_collaborators_edited_record = query.first()

    if trip_collaborators_edited_record:
        for key, value in {
            "trip_id": trip_id,
            "user_id": user_id,
            "permission_level": permission_level,
        }.items():
            setattr(trip_collaborators_edited_record, key, value)

        db.commit()

        # db.refresh(trip_collaborators_edited_record)

        trip_collaborators_edited_record = (
            trip_collaborators_edited_record.to_dict()
            if hasattr(trip_collaborators_edited_record, "to_dict")
            else vars(trip_collaborators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_edited_record": trip_collaborators_edited_record},
    }
    return res


async def get_trip_collaborators(request: Request, db: Session):

    query = db.query(models.TripCollaborators)

    trip_collaborators_all = query.all()
    trip_collaborators_all = (
        [new_data.to_dict() for new_data in trip_collaborators_all]
        if trip_collaborators_all
        else trip_collaborators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trip_collaborators_all": trip_collaborators_all},
    }
    return res


async def put_trips_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTripsId,
):
    id: Union[int, float] = raw_data.id
    owner_user_id: Union[int, float] = raw_data.owner_user_id
    name: str = raw_data.name
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: datetime.date = convert_to_datetime(raw_data.end_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))
    trips_edited_record = query.first()

    if trips_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "end_date_dt": end_date_dt,
            "created_at_dt": created_at_dt,
            "owner_user_id": owner_user_id,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(trips_edited_record, key, value)

        db.commit()

        # db.refresh(trips_edited_record)

        trips_edited_record = (
            trips_edited_record.to_dict()
            if hasattr(trips_edited_record, "to_dict")
            else vars(trips_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_edited_record": trips_edited_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "last_name": last_name,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_item_costs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ItemCosts)
    query = query.filter(and_(models.ItemCosts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        item_costs_deleted = record_to_delete.to_dict()
    else:
        item_costs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"item_costs_deleted": item_costs_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_mayson_platform_auth = models.MaysonPlatformAuth(**record_to_be_added)
    db.add(new_mayson_platform_auth)
    db.commit()
    # db.refresh(new_mayson_platform_auth)
    post_user_record = new_mayson_platform_auth.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import datetime
    import jwt

    secret_key = """-----BEGIN PRIVATE KEY-----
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
t+zagSl1jeSEuszKs0v3HFRNiEcRjTv2MDVWiXECggEBAKORIQ2c6wHb7CXAQlbX
KbcM8DdQjxHvBoIDWKcTZ7j+A0pGAoJYr5KOzWvw/1QZZtqn81vhlH96sjF80Ld7
07d+4GjrCK2yfZMYJkBMVHZtCWKspD4lK6mJxPiNYvTOCI79F2xf5fxFhknXZ73f
qg/BfWmiJdeJ94/vnCZT0ZL02SgOFvO0exRG3XImMEPMtYZVawCroYFcF4ryeFzM
HAEmk4WgQK8gNKSF6ZgYZqhedD87sKqM97ViESs8L3aWa11p2lp/lc1vh0SckQ7C
k91IKoMDheUdyR3dtUNF+1ryWeGhg10t4VZ051jXlkF6LiS1za1eHvCK6VCt80EK
ETECggEBAO168AH7oudFzyF2AEnRgPZ3E4Ck94XLrqHk3MyuE/oc6IfMncBIkoOy
a+/mqvGLp8Be1qXrP4/Be0p+zZdKiQklyIMmNr5WCNGMfwVnkVx8Wvi5bzREM1fp
gBrTiI7tqzYOu3nbz2JQYGK2UQnNKDfRvTBMLN2h7WfWifHK+1PI9ejgvVcmqJm7
AIgP0foA/S8/xD12rVGnY0P0hOSzcDALlI7Var145ustnQGKE2tnQHB9uMop6mL4
TNpYWcP3UdNAvLcqVswUMU3flKb5q5+X/6php1fn9HYGNk6ubMRFVgTKdulBeF2o
nEpkDDsvnW1du3wgILMLYq0u/3Ol+xQ=
-----END PRIVATE KEY-----
"""
    bs_jwt_payload = {
        "exp": int(datetime.datetime.now(datetime.timezone.utc).timestamp() + 10080),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res
