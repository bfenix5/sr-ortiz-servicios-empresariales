document.addEventListener('DOMContentLoaded', () => {
    // DEJE ESTA VARIABLE VACÍA POR AHORA.
    // Una vez que despleguemos el backend, pondremos la URL pública aquí.
    const apiUrl = ''; // Por ejemplo: 'https://mi-backend-123.onrender.com'
    let clientsData = [];
    let citasData = [];
    let currentJornada = null;

    // --- Vistas ---
    const mainView = document.getElementById('main-view');
    const patientView = document.getElementById('patient-view');

    // --- Elementos Comunes ---
    const clientList = document.getElementById('client-list');
    const citaList = document.getElementById('cita-list');
    const addClientBtn = document.getElementById('add-client-btn');
    const addCitaBtn = document.getElementById('add-cita-btn');

    // --- Elementos de Cliente ---
    const clientModal = document.getElementById('client-modal');
    const clientModalTitle = document.getElementById('client-modal-title');
    const closeClientModalBtn = clientModal.querySelector('.close-btn');
    const clientForm = document.getElementById('client-form');
    const deleteClientBtn = document.getElementById('delete-client-btn');

    // --- Elementos de Cita ---
    const citaModal = document.getElementById('cita-modal');
    const citaModalTitle = document.getElementById('cita-modal-title');
    const closeCitaModalBtn = citaModal.querySelector('.close-btn');
    const citaForm = document.getElementById('cita-form');
    const clientSelect = citaForm.querySelector('select[name="cliente_id"]');
    const deleteCitaBtn = document.getElementById('delete-cita-btn');

    // --- Elementos de Paciente ---
    const patientViewTitle = document.getElementById('patient-view-title');
    const patientList = document.getElementById('patient-list');
    const addPatientBtn = document.getElementById('add-patient-btn');
    const backToMainBtn = document.getElementById('back-to-main-btn');
    const patientModal = document.getElementById('patient-modal');
    const patientModalTitle = document.getElementById('patient-modal-title');
    const closePatientModalBtn = patientModal.querySelector('.close-btn');
    const patientForm = document.getElementById('patient-form');
    const deletePatientBtn = document.getElementById('delete-patient-btn');

    // --- Lógica de Vistas ---
    const showMainView = () => {
        patientView.style.display = 'none';
        mainView.style.display = 'block';
        currentJornada = null;
    };

    const showPatientView = async (cita) => {
        mainView.style.display = 'none';
        patientView.style.display = 'block';
        currentJornada = cita;
        
        const client = clientsData.find(c => c.id === cita.cliente_id);
        patientViewTitle.textContent = `Pacientes de: ${client.nombre_empresa}`;
        
        try {
            const response = await fetch(`${apiUrl}/pacientes/?jornada_id=${cita.id}`);
            if (!response.ok) throw new Error('Error al cargar pacientes');
            const pacientes = await response.json();
            renderPatients(pacientes);
        } catch (error) {
            console.error(error);
            patientList.innerHTML = '<p>No se pudieron cargar los pacientes.</p>';
        }
    };

    // --- Funciones de Renderizado ---
    const renderClients = () => {
        clientList.innerHTML = '';
        clientSelect.innerHTML = '<option value="">Seleccione un cliente</option>';
        clientsData.forEach(client => {
            const clientItem = document.createElement('div');
            clientItem.className = 'list-item';
            clientItem.innerHTML = `<h4>${client.nombre_empresa}</h4><p>Contacto: ${client.contacto_nombre}</p>`;
            clientItem.addEventListener('click', () => openClientModal(client));
            clientList.appendChild(clientItem);

            const option = document.createElement('option');
            option.value = client.id;
            option.textContent = client.nombre_empresa;
            clientSelect.appendChild(option);
        });
    };

    const renderCitas = () => {
        citaList.innerHTML = '';
        citasData.forEach(cita => {
            const client = clientsData.find(c => c.id === cita.cliente_id);
            const clientName = client ? client.nombre_empresa : 'Cliente no encontrado';
            const citaItem = document.createElement('div');
            citaItem.className = 'list-item';
            citaItem.innerHTML = `<h4>${cita.tipo_cita} - ${clientName}</h4><p>Fecha: ${new Date(cita.fecha + 'T00:00:00').toLocaleDateString()}</p>`;
            
            if (cita.tipo_cita === 'Jornada de Servicio') {
                citaItem.addEventListener('click', () => showPatientView(cita));
            } else {
                citaItem.addEventListener('click', () => openCitaModal(cita));
            }
            citaList.appendChild(citaItem);
        });
    };

    const renderPatients = (pacientes) => {
        patientList.innerHTML = '';
        pacientes.forEach(paciente => {
            const patientItem = document.createElement('div');
            patientItem.className = 'list-item';
            patientItem.innerHTML = `<h4>${paciente.nombre_paciente}</h4><p>Montura: ${paciente.montura || 'N/A'} | Precio: $${paciente.precio_venta}</p>`;
            patientItem.addEventListener('click', () => openPatientModal(paciente));
            patientList.appendChild(patientItem);
        });
    };

    // --- Lógica de la API (Carga inicial) ---
    const fetchData = async () => {
        try {
            const [clientsRes, citasRes] = await Promise.all([
                fetch(`${apiUrl}/clientes/`),
                fetch(`${apiUrl}/citas/`)
            ]);
            if (!clientsRes.ok) throw new Error('Error al cargar clientes');
            if (!citasRes.ok) throw new Error('Error al cargar citas');
            
            clientsData = await clientsRes.json();
            citasData = await citasRes.json();
            
            renderClients();
            renderCitas();
        } catch (error) {
            console.error(error);
            clientList.innerHTML = '<p>Error al cargar los datos.</p>';
        }
    };

    // --- Lógica de Modales ---
    const openClientModal = (client = null) => {
        clientForm.reset();
        if (client) {
            clientModalTitle.textContent = 'Editar Cliente';
            clientForm.id.value = client.id;
            clientForm.nombre_empresa.value = client.nombre_empresa;
            clientForm.contacto_nombre.value = client.contacto_nombre;
            clientForm.contacto_telefono.value = client.contacto_telefono;
            clientForm.contacto_email.value = client.contacto_email;
            deleteClientBtn.style.display = 'block';
        } else {
            clientModalTitle.textContent = 'Añadir Nuevo Cliente';
            deleteClientBtn.style.display = 'none';
        }
        clientModal.style.display = 'block';
    };

    const openCitaModal = (cita = null) => {
        citaForm.reset();
        if (cita) {
            citaModalTitle.textContent = 'Editar Cita';
            citaForm.id.value = cita.id;
            citaForm.cliente_id.value = cita.cliente_id;
            citaForm.fecha.value = cita.fecha;
            citaForm.tipo_cita.value = cita.tipo_cita;
            deleteCitaBtn.style.display = 'block';
        } else {
            citaModalTitle.textContent = 'Agendar Nueva Cita';
            deleteCitaBtn.style.display = 'none';
        }
        citaModal.style.display = 'block';
    };
    
    const openPatientModal = (patient = null) => {
        patientForm.reset();
        patientForm.jornada_id.value = currentJornada.id;
        if (patient) {
            patientModalTitle.textContent = 'Editar Paciente';
            patientForm.id.value = patient.id;
            patientForm.nombre_paciente.value = patient.nombre_paciente;
            patientForm.receta.value = patient.receta;
            patientForm.montura.value = patient.montura;
            patientForm.precio_venta.value = patient.precio_venta;
            patientForm.es_cortesia.checked = patient.es_cortesia;
            deletePatientBtn.style.display = 'block';
        } else {
            patientModalTitle.textContent = 'Añadir Nuevo Paciente';
            deletePatientBtn.style.display = 'none';
        }
        patientModal.style.display = 'block';
    };

    const closeModal = (modal) => {
        modal.style.display = 'none';
    };

    // --- Event Listeners ---
    addClientBtn.addEventListener('click', () => openClientModal());
    addCitaBtn.addEventListener('click', () => openCitaModal());
    addPatientBtn.addEventListener('click', () => openPatientModal());
    backToMainBtn.addEventListener('click', showMainView);

    closeClientModalBtn.addEventListener('click', () => closeModal(clientModal));
    closeCitaModalBtn.addEventListener('click', () => closeModal(citaModal));
    closePatientModalBtn.addEventListener('click', () => closeModal(patientModal));

    window.addEventListener('click', (event) => {
        if (event.target === clientModal) closeModal(clientModal);
        if (event.target === citaModal) closeModal(citaModal);
        if (event.target === patientModal) closeModal(patientModal);
    });

    // --- Lógica de Formularios (Submit) ---
    clientForm.addEventListener('submit', async (event) => {
        event.preventDefault();
        const id = clientForm.id.value;
        const method = id ? 'PUT' : 'POST';
        const url = id ? `${apiUrl}/clientes/${id}` : `${apiUrl}/clientes/`;
        
        const formData = new FormData(clientForm);
        const data = Object.fromEntries(formData.entries());
        delete data.id;

        try {
            const response = await fetch(url, {
                method,
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            if (!response.ok) throw new Error('La operación del cliente falló');
            closeModal(clientModal);
            fetchData();
        } catch (error) {
            console.error(error);
            alert('Error al guardar el cliente.');
        }
    });

    citaForm.addEventListener('submit', async (event) => {
        event.preventDefault();
        const id = citaForm.id.value;
        const method = id ? 'PUT' : 'POST';
        const url = id ? `${apiUrl}/citas/${id}` : `${apiUrl}/citas/`;

        const formData = new FormData(citaForm);
        const data = Object.fromEntries(formData.entries());
        delete data.id;

        try {
            const response = await fetch(url, {
                method,
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            if (!response.ok) throw new Error('La operación de la cita falló');
            closeModal(citaModal);
            fetchData();
        } catch (error) {
            console.error(error);
            alert('Error al guardar la cita.');
        }
    });

    patientForm.addEventListener('submit', async (event) => {
        event.preventDefault();
        const id = patientForm.id.value;
        const method = id ? 'PUT' : 'POST';
        const url = id ? `${apiUrl}/pacientes/${id}` : `${apiUrl}/pacientes/`;
        
        const formData = new FormData(patientForm);
        const data = Object.fromEntries(formData.entries());
        data.es_cortesia = patientForm.es_cortesia.checked;
        delete data.id;

        try {
            const response = await fetch(url, {
                method,
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            if (!response.ok) {
                const err = await response.json();
                throw new Error(err.detail || 'La operación del paciente falló');
            }
            closeModal(patientModal);
            showPatientView(currentJornada); // Recargar la vista de pacientes
        } catch (error) {
            console.error(error);
            alert(`Error al guardar el paciente: ${error.message}`);
        }
    });

    // --- Lógica de Eliminación ---
    deleteClientBtn.addEventListener('click', async () => {
        const id = clientForm.id.value;
        if (confirm('¿Estás seguro de que quieres eliminar este cliente?')) {
            try {
                const response = await fetch(`${apiUrl}/clientes/${id}`, { method: 'DELETE' });
                if (!response.ok) throw new Error('Error al eliminar');
                closeModal(clientModal);
                fetchData();
            } catch (error) {
                console.error(error);
                alert('No se pudo eliminar el cliente.');
            }
        }
    });

    deleteCitaBtn.addEventListener('click', async () => {
        const id = citaForm.id.value;
        if (confirm('¿Estás seguro de que quieres eliminar esta cita?')) {
            try {
                const response = await fetch(`${apiUrl}/citas/${id}`, { method: 'DELETE' });
                if (!response.ok) throw new Error('Error al eliminar');
                closeModal(citaModal);
                fetchData();
            } catch (error) {
                console.error(error);
                alert('No se pudo eliminar la cita.');
            }
        }
    });

    deletePatientBtn.addEventListener('click', async () => {
        const id = patientForm.id.value;
        if (confirm('¿Estás seguro de que quieres eliminar este paciente?')) {
            try {
                const response = await fetch(`${apiUrl}/pacientes/${id}`, { method: 'DELETE' });
                if (!response.ok) throw new Error('Error al eliminar');
                closeModal(patientModal);
                showPatientView(currentJornada);
            } catch (error) {
                console.error(error);
                alert('No se pudo eliminar el paciente.');
            }
        }
    });

    // --- Carga Inicial ---
    fetchData();
});