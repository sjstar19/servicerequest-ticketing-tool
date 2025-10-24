# models.py
from datetime import datetime
from sqlalchemy import (Column, Integer, String, DateTime, Boolean, ForeignKey,
                        Text, create_engine, event)
from sqlalchemy.dialects.mssql import TINYINT
from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.ext.declarative import declarative_base
Base = declarative_base()

import os

Base = declarative_base()

class Role(Base):
    __tablename__ = 'Roles'
    RoleId = Column(TINYINT, primary_key=True, autoincrement=True)
    RoleName = Column(String(50), nullable=False, unique=True)

class User(Base):
    __tablename__ = 'Users'
    UserId = Column(Integer, primary_key=True, autoincrement=True)
    EmployeeId = Column(String(50), nullable=False, unique=True)
    FullName = Column(String(200), nullable=False)
    Email = Column(String(255), nullable=False, unique=True)
    Phone = Column(String(50))
    PasswordHash = Column(String(500), nullable=False)
    ProfileImagePath = Column(String(500))
    IsActive = Column(Boolean, default=True)
    CreatedAt = Column(DateTime, default=datetime.utcnow)
    LastLogin = Column(DateTime)

class UserRole(Base):
    __tablename__ = 'UserRoles'
    UserId = Column(Integer, ForeignKey('Users.UserId'), primary_key=True)
    RoleId = Column(TINYINT, ForeignKey('Roles.RoleId'), primary_key=True)

class Team(Base):
    __tablename__ = 'Teams'
    TeamId = Column(Integer, primary_key=True, autoincrement=True)
    TeamName = Column(String(150), nullable=False)
    TeamLeadUserId = Column(Integer, ForeignKey('Users.UserId'))

class UserTeam(Base):
    __tablename__ = 'UserTeams'
    UserId = Column(Integer, ForeignKey('Users.UserId'), primary_key=True)
    TeamId = Column(Integer, ForeignKey('Teams.TeamId'), primary_key=True)

class TicketType(Base):
    __tablename__ = 'TicketTypes'
    TicketTypeId = Column(TINYINT, primary_key=True, autoincrement=True)
    Name = Column(String(100), nullable=False)

class TicketPriority(Base):
    __tablename__ = 'TicketPriorities'
    PriorityId = Column(TINYINT, primary_key=True, autoincrement=True)
    PriorityName = Column(String(50), nullable=False)

class Ticket(Base):
    __tablename__ = 'Tickets'
    TicketId = Column(Integer, primary_key=True, autoincrement=True)
    SRNumber = Column(String(50), nullable=False, unique=True)
    Title = Column(String(300), nullable=False)
    Description = Column(Text)
    RequestorUserId = Column(Integer, ForeignKey('Users.UserId'), nullable=False)
    AssignedToUserId = Column(Integer, ForeignKey('Users.UserId'))
    TeamId = Column(Integer, ForeignKey('Teams.TeamId'))
    TicketTypeId = Column(TINYINT, ForeignKey('TicketTypes.TicketTypeId'), nullable=False)
    PriorityId = Column(TINYINT, ForeignKey('TicketPriorities.PriorityId'))
    IsIncident = Column(Boolean, default=False)
    Status = Column(String(50), default='New')
    CreatedAt = Column(DateTime, default=datetime.utcnow)
    UpdatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    ResolvedAt = Column(DateTime)
    ClosedAt = Column(DateTime)
    SLAMinutes = Column(Integer)
    Severity = Column(String(50))

class TicketHistory(Base):
    __tablename__ = 'TicketHistory'
    HistoryId = Column(Integer, primary_key=True, autoincrement=True)
    TicketId = Column(Integer, ForeignKey('Tickets.TicketId'))
    ActionType = Column(String(100))
    ActionByUserId = Column(Integer, ForeignKey('Users.UserId'))
    FromValue = Column(String(200))
    ToValue = Column(String(200))
    Comment = Column(Text)
    CreatedAt = Column(DateTime, default=datetime.utcnow)

class TicketAttachment(Base):
    __tablename__ = 'TicketAttachments'
    AttachmentId = Column(Integer, primary_key=True, autoincrement=True)
    TicketId = Column(Integer, ForeignKey('Tickets.TicketId'))
    UploadedByUserId = Column(Integer, ForeignKey('Users.UserId'))
    FilePath = Column(String(1000))
    FileName = Column(String(500))
    CreatedAt = Column(DateTime, default=datetime.utcnow)

class AuditTrail(Base):
    __tablename__ = 'AuditTrail'
    AuditId = Column(Integer, primary_key=True, autoincrement=True)
    EventSource = Column(String(100))
    EventType = Column(String(100))
    EventData = Column(Text)
    CreatedAt = Column(DateTime, default=datetime.utcnow)
