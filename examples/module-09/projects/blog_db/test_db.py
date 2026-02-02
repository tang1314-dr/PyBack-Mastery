"""
博客数据库测试文件

使用pytest测试博客数据库的各种功能

安装依赖：
pip install pytest sqlalchemy

运行测试：
pytest test_db.py -v
"""

import pytest
import os
import sys
from datetime import datetime

# 添加solution目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'solution'))

from models import BlogDatabase, User, Post, Category, Tag, Comment

class TestBlogDatabase:
    """博客数据库测试类"""
    
    @pytest.fixture
    def db(self):
        """创建测试数据库"""
        test_db_file = "test_blog.db"
        if os.path.exists(test_db_file):
            os.remove(test_db_file)
        
        blog_db = BlogDatabase(f"sqlite:///{test_db_file}")
        blog_db.create_tables()
        
        yield blog_db
        
        # 清理
        if os.path.exists(test_db_file):
            os.remove(test_db_file)
    
    @pytest.fixture
    def sample_data(self, db):
        """创建示例数据"""
        # 创建用户
        user1 = db.create_user("testuser1", "test1@example.com", "hash1")
        user2 = db.create_user("testuser2", "test2@example.com", "hash2")
        
        # 创建分类
        category1 = db.create_category("技术", "技术文章")
        category2 = db.create_category("生活", "生活随笔")
        
        # 创建文章
        post1 = db.create_post(
            "测试文章1",
            "这是第一篇测试文章的内容",
            user1.id,
            category1.id,
            "测试摘要1",
            ["测试", "Python"]
        )
        
        post2 = db.create_post(
            "测试文章2",
            "这是第二篇测试文章的内容",
            user2.id,
            category2.id,
            "测试摘要2",
            ["测试", "生活"]
        )
        
        # 发布文章
        session = db.get_session()
        try:
            post1_obj = session.query(Post).filter(Post.id == post1.id).first()
            post2_obj = session.query(Post).filter(Post.id == post2.id).first()
            if post1_obj:
                post1_obj.is_published = True
            if post2_obj:
                post2_obj.is_published = True
            session.commit()
        finally:
            session.close()
        
        return {
            'users': [user1, user2],
            'categories': [category1, category2],
            'posts': [post1, post2]
        }
    
    def test_create_user(self, db):
        """测试创建用户"""
        user = db.create_user("testuser", "test@example.com", "hashed_password")
        
        assert user is not None
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.is_active == True
        assert user.created_at is not None
    
    def test_create_duplicate_user(self, db):
        """测试创建重复用户"""
        db.create_user("testuser", "test@example.com", "hash1")
        duplicate_user = db.create_user("testuser", "test@example.com", "hash2")
        
        assert duplicate_user is None
    
    def test_get_user_by_id(self, db, sample_data):
        """测试根据ID获取用户"""
        user_id = sample_data['users'][0].id
        user = db.get_user_by_id(user_id)
        
        assert user is not None
        assert user.id == user_id
        assert user.username == "testuser1"
    
    def test_get_user_by_username(self, db, sample_data):
        """测试根据用户名获取用户"""
        user = db.get_user_by_username("testuser1")
        
        assert user is not None
        assert user.username == "testuser1"
        assert user.email == "test1@example.com"
    
    def test_create_category(self, db):
        """测试创建分类"""
        category = db.create_category("测试分类", "这是一个测试分类")
        
        assert category is not None
        assert category.name == "测试分类"
        assert category.description == "这是一个测试分类"
    
    def test_get_all_categories(self, db, sample_data):
        """测试获取所有分类"""
        categories = db.get_all_categories()
        
        assert len(categories) == 2
        category_names = [cat.name for cat in categories]
        assert "技术" in category_names
        assert "生活" in category_names
    
    def test_create_tag(self, db):
        """测试创建标签"""
        tag = db.create_tag("测试标签")
        
        assert tag is not None
        assert tag.name == "测试标签"
    
    def test_get_or_create_tag(self, db):
        """测试获取或创建标签"""
        # 创建新标签
        tag1 = db.get_or_create_tag("新标签")
        assert tag1 is not None
        assert tag1.name == "新标签"
        
        # 获取已存在的标签
        tag2 = db.get_or_create_tag("新标签")
        assert tag2 is not None
        assert tag2.id == tag1.id
    
    def test_create_post(self, db, sample_data):
        """测试创建文章"""
        user_id = sample_data['users'][0].id
        category_id = sample_data['categories'][0].id
        
        post = db.create_post(
            "新测试文章",
            "这是新文章的内容",
            user_id,
            category_id,
            "新文章摘要",
            ["新标签1", "新标签2"]
        )
        
        assert post is not None
        assert post.title == "新测试文章"
        assert post.author_id == user_id
        assert post.category_id == category_id
        assert post.is_published == False
        assert post.view_count == 0
    
    def test_get_post_by_id(self, db, sample_data):
        """测试根据ID获取文章"""
        post_id = sample_data['posts'][0].id
        post = db.get_post_by_id(post_id)
        
        assert post is not None
        assert post.id == post_id
        assert post.title == "测试文章1"
    
    def test_get_posts_by_author(self, db, sample_data):
        """测试获取作者的文章"""
        author_id = sample_data['users'][0].id
        posts = db.get_posts_by_author(author_id)
        
        assert len(posts) == 1
        assert posts[0].author_id == author_id
        assert posts[0].title == "测试文章1"
    
    def test_get_posts_by_category(self, db, sample_data):
        """测试获取分类下的文章"""
        category_id = sample_data['categories'][0].id
        posts = db.get_posts_by_category(category_id)
        
        assert len(posts) == 1
        assert posts[0].category_id == category_id
        assert posts[0].is_published == True
    
    def test_get_published_posts(self, db, sample_data):
        """测试获取已发布文章"""
        posts = db.get_published_posts()
        
        assert len(posts) == 2
        for post in posts:
            assert post.is_published == True
    
    def test_search_posts(self, db, sample_data):
        """测试搜索文章"""
        # 搜索标题
        results = db.search_posts("测试文章1")
        assert len(results) == 1
        assert results[0].title == "测试文章1"
        
        # 搜索内容
        results = db.search_posts("第一篇")
        assert len(results) == 1
        
        # 搜索不存在的内容
        results = db.search_posts("不存在的内容")
        assert len(results) == 0
    
    def test_update_post_view_count(self, db, sample_data):
        """测试更新文章浏览量"""
        post_id = sample_data['posts'][0].id
        
        # 初始浏览量应该是0
        post = db.get_post_by_id(post_id)
        assert post.view_count == 0
        
        # 更新浏览量
        db.update_post_view_count(post_id)
        
        # 验证浏览量增加
        updated_post = db.get_post_by_id(post_id)
        assert updated_post.view_count == 1
    
    def test_create_comment(self, db, sample_data):
        """测试创建评论"""
        post_id = sample_data['posts'][0].id
        author_id = sample_data['users'][1].id
        
        comment = db.create_comment("这是一条测试评论", author_id, post_id)
        
        assert comment is not None
        assert comment.content == "这是一条测试评论"
        assert comment.author_id == author_id
        assert comment.post_id == post_id
        assert comment.parent_id is None
        assert comment.is_approved == True
    
    def test_create_comment_reply(self, db, sample_data):
        """测试创建评论回复"""
        post_id = sample_data['posts'][0].id
        author_id = sample_data['users'][1].id
        
        # 创建父评论
        parent_comment = db.create_comment("父评论", author_id, post_id)
        
        # 创建回复
        reply = db.create_comment("这是回复", author_id, post_id, parent_comment.id)
        
        assert reply is not None
        assert reply.parent_id == parent_comment.id
    
    def test_get_post_comments(self, db, sample_data):
        """测试获取文章评论"""
        post_id = sample_data['posts'][0].id
        author_id = sample_data['users'][1].id
        
        # 创建几条评论
        db.create_comment("评论1", author_id, post_id)
        db.create_comment("评论2", author_id, post_id)
        
        comments = db.get_post_comments(post_id)
        
        assert len(comments) == 2
        assert all(comment.post_id == post_id for comment in comments)
        assert all(comment.is_approved == True for comment in comments)
    
    def test_get_comment_replies(self, db, sample_data):
        """测试获取评论回复"""
        post_id = sample_data['posts'][0].id
        author_id = sample_data['users'][1].id
        
        # 创建父评论
        parent_comment = db.create_comment("父评论", author_id, post_id)
        
        # 创建回复
        db.create_comment("回复1", author_id, post_id, parent_comment.id)
        db.create_comment("回复2", author_id, post_id, parent_comment.id)
        
        replies = db.get_comment_replies(parent_comment.id)
        
        assert len(replies) == 2
        assert all(reply.parent_id == parent_comment.id for reply in replies)
    
    def test_get_blog_statistics(self, db, sample_data):
        """测试获取博客统计"""
        # 添加一些评论
        post_id = sample_data['posts'][0].id
        author_id = sample_data['users'][1].id
        db.create_comment("测试评论", author_id, post_id)
        
        stats = db.get_blog_statistics()
        
        assert stats['users_count'] == 2
        assert stats['posts_count'] == 2
        assert stats['published_posts_count'] == 2
        assert stats['comments_count'] == 1
        assert stats['categories_count'] == 2
        assert stats['tags_count'] >= 2  # 至少有测试创建的标签
        assert stats['total_views'] == 0  # 初始浏览量为0
    
    def test_get_popular_posts(self, db, sample_data):
        """测试获取热门文章"""
        # 更新一些文章的浏览量
        db.update_post_view_count(sample_data['posts'][0].id)
        db.update_post_view_count(sample_data['posts'][0].id)
        db.update_post_view_count(sample_data['posts'][1].id)
        
        popular_posts = db.get_popular_posts(5)
        
        assert len(popular_posts) == 2
        # 第一篇文章浏览量更高，应该排在前面
        assert popular_posts[0].view_count >= popular_posts[1].view_count
    
    def test_get_recent_comments(self, db, sample_data):
        """测试获取最新评论"""
        post_id = sample_data['posts'][0].id
        author_id = sample_data['users'][1].id
        
        # 创建几条评论
        db.create_comment("评论1", author_id, post_id)
        db.create_comment("评论2", author_id, post_id)
        db.create_comment("评论3", author_id, post_id)
        
        recent_comments = db.get_recent_comments(2)
        
        assert len(recent_comments) == 2
        # 应该按创建时间倒序排列
        assert recent_comments[0].created_at >= recent_comments[1].created_at
    
    def test_post_tag_relationship(self, db, sample_data):
        """测试文章标签关系"""
        session = db.get_session()
        try:
            post = session.query(Post).filter(Post.id == sample_data['posts'][0].id).first()
            
            # 验证文章有标签
            assert len(post.tags) >= 1
            
            # 验证标签名称
            tag_names = [tag.name for tag in post.tags]
            assert "测试" in tag_names
            assert "Python" in tag_names
            
        finally:
            session.close()
    
    def test_user_post_relationship(self, db, sample_data):
        """测试用户文章关系"""
        session = db.get_session()
        try:
            user = session.query(User).filter(User.id == sample_data['users'][0].id).first()
            
            # 验证用户有文章
            assert len(user.posts) == 1
            assert user.posts[0].title == "测试文章1"
            
        finally:
            session.close()

if __name__ == "__main__":
    pytest.main([__file__, "-v"])