import { useState, useEffect } from 'react';
import { contactsAPI, categoriesAPI } from './api';
import './ContactManager.css';

function ContactManager({ onLogout }) {
  const [contacts, setContacts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [editingContact, setEditingContact] = useState(null);
  
  const [formData, setFormData] = useState({
    name: '',
    phone: '',
    email: '',
    city: '',
    category_id: ''
  });

  const [showCategoryForm, setShowCategoryForm] = useState(false);
  const [newCategoryName, setNewCategoryName] = useState('');

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const [contactsData, categoriesData] = await Promise.all([
        contactsAPI.getAll(),
        categoriesAPI.getAll()
      ]);
      setContacts(contactsData);
      setCategories(categoriesData);
      setError('');
    } catch (err) {
      setError(err.message);
      if (err.message.includes('401') || err.message.includes('Unauthorized')) {
        localStorage.removeItem('token');
        onLogout();
      }
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editingContact) {
        await contactsAPI.update(editingContact.id, formData);
      } else {
        await contactsAPI.create(formData);
      }
      setFormData({ name: '', phone: '', email: '', city: '', category_id: '' });
      setEditingContact(null);
      loadData();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleEdit = (contact) => {
    setEditingContact(contact);
    setFormData({
      name: contact.name,
      phone: contact.phone,
      email: contact.email || '',
      city: contact.city || '',
      category_id: contact.category_id || ''
    });
  };

  const handleDelete = async (id) => {
    if (!confirm('Are you sure you want to delete this contact?')) return;
    try {
      await contactsAPI.delete(id);
      loadData();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleCancelEdit = () => {
    setEditingContact(null);
    setFormData({ name: '', phone: '', email: '', city: '', category_id: '' });
  };

  const handleAddCategory = async (e) => {
    e.preventDefault();
    if (!newCategoryName.trim()) return;
    try {
      await categoriesAPI.create(newCategoryName);
      setNewCategoryName('');
      setShowCategoryForm(false);
      loadData();
    } catch (err) {
      setError(err.message);
    }
  };

  const getCategoryName = (categoryId) => {
    const category = categories.find(c => c.id === categoryId);
    return category ? category.name : '';
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    onLogout();
  };

  if (loading) {
    return <div className="loading">Loading...</div>;
  }

  return (
    <div className="contact-manager">
      <div className="header">
        <h1>Contact Manager</h1>
        <button className="logout-btn" onClick={handleLogout}>Logout</button>
      </div>

      {error && <div className="error-message">{error}</div>}

      <div className="form-container">
        <h2>{editingContact ? 'Edit Contact' : 'Add New Contact'}</h2>
        <form onSubmit={handleSubmit}>
          <input
            type="text"
            placeholder="Name *"
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            required
          />
          <input
            type="text"
            placeholder="Phone *"
            value={formData.phone}
            onChange={(e) => setFormData({ ...formData, phone: e.target.value })}
            required
          />
          <input
            type="email"
            placeholder="Email"
            value={formData.email}
            onChange={(e) => setFormData({ ...formData, email: e.target.value })}
          />
          <input
            type="text"
            placeholder="City"
            value={formData.city}
            onChange={(e) => setFormData({ ...formData, city: e.target.value })}
          />
          <select
            value={formData.category_id}
            onChange={(e) => setFormData({ ...formData, category_id: e.target.value })}
          >
            <option value="">Select Category</option>
            {categories.map(cat => (
              <option key={cat.id} value={cat.id}>{cat.name}</option>
            ))}
          </select>

          <div className="form-actions">
            <button type="submit" className="submit-btn">
              {editingContact ? 'Update' : 'Add'} Contact
            </button>
            {editingContact && (
              <button type="button" className="cancel-btn" onClick={handleCancelEdit}>
                Cancel
              </button>
            )}
          </div>
        </form>

        <div className="category-section">
          {!showCategoryForm ? (
            <button 
              className="add-category-btn" 
              onClick={() => setShowCategoryForm(true)}
            >
              + Add New Category
            </button>
          ) : (
            <form onSubmit={handleAddCategory} className="category-form">
              <input
                type="text"
                placeholder="Category Name"
                value={newCategoryName}
                onChange={(e) => setNewCategoryName(e.target.value)}
                required
              />
              <button type="submit">Add</button>
              <button type="button" onClick={() => setShowCategoryForm(false)}>Cancel</button>
            </form>
          )}
        </div>
      </div>

      <div className="contacts-list">
        <h2>Contacts ({contacts.length})</h2>
        {contacts.length === 0 ? (
          <p className="no-contacts">No contacts yet. Add your first contact above!</p>
        ) : (
          <div className="contacts-grid">
            {contacts.map(contact => (
              <div key={contact.id} className="contact-card">
                <div className="contact-info">
                  <h3>{contact.name}</h3>
                  <p><strong>Phone:</strong> {contact.phone}</p>
                  {contact.email && <p><strong>Email:</strong> {contact.email}</p>}
                  {contact.city && <p><strong>City:</strong> {contact.city}</p>}
                  {contact.category_id && (
                    <span className="category-badge">{getCategoryName(contact.category_id)}</span>
                  )}
                </div>
                <div className="contact-actions">
                  <button className="edit-btn" onClick={() => handleEdit(contact)}>Edit</button>
                  <button className="delete-btn" onClick={() => handleDelete(contact.id)}>Delete</button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default ContactManager;
