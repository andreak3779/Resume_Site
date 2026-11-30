const COURSE_DATA_URL = 'data/courses.json';
const COURSE_SCHEMA_VERSION = 1;
const COURSE_LINK_PREFIX = 'https://app.pluralsight.com/';

document.addEventListener('DOMContentLoaded', () => {
	// Without Bootstrap the tabs cannot switch, so show every section instead.
	if (!window.bootstrap) {
		document.documentElement.classList.add('tabs-unavailable');
	}

	const printButton = document.getElementById('printResume');
	if (printButton) {
		printButton.addEventListener('click', () => {
			window.print();
		});
	}

	const coursesContainer = document.getElementById('pluralsight-courses');
	const coursesStatus = document.getElementById('pluralsight-status');
	if (coursesContainer && coursesStatus) {
		loadCompletedCourses(coursesContainer, coursesStatus);
	}
});

// data/courses.json is generated (see README). Only the status line is announced to screen
// readers; the list itself is not a live region.
async function loadCompletedCourses(container, status) {
	status.textContent = 'Loading completed courses...';

	try {
		const response = await fetch(COURSE_DATA_URL);
		if (!response.ok) {
			throw new Error(`Request failed with status ${response.status}`);
		}

		const data = await response.json();
		if (data.schema_version !== COURSE_SCHEMA_VERSION) {
			showCourseProblem(status, 'The course list is in a format this page does not understand.');
			console.error(`Unknown course list version: ${data.schema_version}`);
			return;
		}

		const items = data.topics.flatMap((topic) => topic.items);
		if (items.length === 0) {
			status.textContent = 'No completed courses available.';
			return;
		}

		const groups = createElement('div', 'course-groups');
		groups.append(...data.topics.map(createTopicGroup));
		container.replaceChildren(createTopicSummary(items.length, data.topics), groups);

		const labs = items.filter((item) => item.kind === 'lab').length;
		status.textContent = `${items.length} completed: ${items.length - labs} courses and ${labs} labs in ${data.topics.length} topics.`;
	} catch (error) {
		console.error('Unable to load completed courses.', error);
		showCourseProblem(status, 'Unable to load completed courses right now.');
	}
}

function showCourseProblem(status, message) {
	status.classList.replace('text-muted', 'text-danger');
	status.textContent = message;
}

// Text is always set with textContent, never as HTML.
function createElement(tag, className, text) {
	const element = document.createElement(tag);
	element.className = className;
	if (text !== undefined) {
		element.textContent = text;
	}
	return element;
}

function createTopicSummary(total, topics) {
	const wrapper = createElement('div', 'course-summary');
	wrapper.appendChild(createSummaryPill('Total', total));
	topics.forEach((topic) => {
		wrapper.appendChild(createSummaryPill(topic.name, topic.items.length));
	});
	return wrapper;
}

function createSummaryPill(label, count) {
	const pill = createElement('div', 'summary-pill');
	pill.append(createElement('span', 'summary-label', label), createElement('strong', '', count));
	return pill;
}

function createTopicGroup(topic) {
	const group = createElement('details', 'course-group');
	group.id = `topic-${topic.id}`;

	const summary = createElement('summary', 'course-group-summary', `${topic.name} (${topic.items.length})`);
	const list = createElement('ul', 'list-group course-list');
	list.append(...topic.items.map(createCourseItem));

	group.append(summary, list);
	return group;
}

function createCourseItem(course) {
	const item = createElement('li', 'list-group-item');

	let title;
	if (course.url.startsWith(COURSE_LINK_PREFIX)) {
		title = createElement('a', 'course-name', course.title);
		title.href = course.url;
		title.target = '_blank';
		title.rel = 'noopener';
	} else {
		title = createElement('span', 'course-name', course.title);
	}

	const isLab = course.kind === 'lab';
	const badge = createElement('span', `badge ms-2 ${isLab ? 'text-bg-info' : 'text-bg-secondary'}`, isLab ? 'Lab' : 'Course');

	item.append(title, badge);
	return item;
}
